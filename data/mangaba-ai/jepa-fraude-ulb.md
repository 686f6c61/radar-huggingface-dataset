# mangaba-ai/jepa-fraude-ulb

## Resumen

`mangaba-ai/jepa-fraude-ulb` es un codificador experimental de deteccion de fraude en transacciones financieras desarrollado por Mangaba AI (Brasil). Se trata de un modelo de clasificacion tabular/secuencial entrenado con la arquitectura JEPA (Joint-Embedding Predictive Architecture), un enfoque de aprendizaje autosupervisado que predice en el espacio latente en lugar de reconstruir las entradas. Sobre el codificador se anade una cabeza de clasificacion binaria de fraude.

El modelo se ha evaluado sobre ventanas de 32 transacciones del dataset publico ULB (el conocido Credit Card Fraud Detection de Kaggle), con una division temporal 70/10/20. El autor documenta de forma explicita que el modelo no supera de manera consistente al baseline clasico HistGradientBoosting, por lo que el propio autor lo marca como estado experimental y legado, mantenido unicamente como registro historico de la linea.

La relevancia practica es limitada: se trata de una pieza de investigacion interna de Mangaba AI en su linea de "decision, riesgo y fraude", sustituida por modelos posteriores como `jepa-sigreg-ulb`. El repositorio tiene 0 GB de tamano declarado y no redistribuye el dataset, solo los pesos y el codigo de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder pre-norm con predicion JEPA en espacio latente |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32 transacciones consecutivas por tiempo (ventana) |
| Tipos de cuantizacion | no disponible (pesos PyTorch en bf16 durante entrenamiento) |
| Idiomas soportados | pt (portugues) segun metadatos; el modelo opera sobre variables tabulares, no sobre texto libre |
| Licencia | mangaba-proprietary (license_name: mangaba-proprietary, licencia propietaria de Mangaba AI) |
| Formato de pesos | PyTorch `.pt` (`encoder_c4.pt`, `fraud_best_c4.pt`) |

## Arquitectura y entrenamiento

El codificador es un Transformer pre-norm de 6 capas, dimension 128 y 4 cabezas de atencion. Sobre las representaciones se aplica un preditor de 2 capas que reconstruye posiciones mascaradas (ratio de mascara 0,5) en el espacio latente. El objetivo JEPA utiliza un target EMA con momentum entre 0,996 y 1,0, junto con terminos de varianza y covarianza para evitar el colapso de representaciones. El preentrenamiento se realizo durante 3000 pasos con batch de 64 por GPU, acumulacion de gradiente 2 y precision bf16, distribuido con DDP sobre 2x NVIDIA L40S (sin P2P entre GPUs, por lo que la all-reduce pasa por el host).

El ajuste fino anade una cabeza de clasificacion de fraude entrenada con perdida BCE ponderada por clase, learning rate de 3e-5 para el encoder y 1e-3 para la cabeza, durante 8 epocas, con seleccion de la mejor epoca segun Average Precision en el conjunto de desarrollo. Los datos provienen del mirror `David-Egea/Creditcard-fraud-detection` del dataset ULB, convertidos mediante el script `prep_ulb.py` incluido en el repositorio.

## Capacidades

- Clasificacion binaria de fraude sobre ventanas de 32 transacciones consecutivas ordenadas temporalmente.
- Representaciones autosupervisadas aprendidas con JEPA, potencialmente reutilizables como encoder para tareas aguas abajo.
- Aprendizaje de patrones secuenciales en datos tabulares (montos, tiempos, variables derivadas del dataset ULB).
- No dispone de generacion de texto, razonamiento en lenguaje natural, codigo ni capacidades multimodales.
- No se documenta soporte de tool calling, function calling ni uso como agente.
- Capacidades multilingues: no disponibles en la practica, al operar sobre variables tabulares (el tag `pt` es solo de metadatos).

## Casos de uso

- Investigacion academica sobre JEPA aplicado a datos tabulares: el bloque `train_jepa.py` permite reproducir y extender el preentrenamiento para explorar objetivos autosupervisados en series financieras.
- Comparativa de metodos de deteccion de fraude: el modelo sirve como referencia experimental frente a baselines clasicos como HistGradientBoosting o regresiones logisticas.
- Deteccion de anomalias en series de transacciones ordenadas por tiempo: la ventana de 32 transacciones captura patrones de corto plazo utiles en escenarios donde no hay identificador de cliente.
- Prototipado interno de la linea "decision, riesgo y fraude" de Mangaba AI: util como punto de partida para modelos propietarios en produccion on-premise.
- Estudio de tecnicas anti-colapso (variance-covariance regularization) en embeddings tabulares: implementadas de forma explicita en el codigo.
- Investigacion sobre personalizacion con EMA target para modelado de series temporales financieras.
- Nota: por su caracter experimental y por no superar al baseline, no se recomienda su uso directo en produccion.

## Benchmarks y rendimiento

Resultados medidos sobre las ventanas del dataset ULB, con division temporal 70/10/20 (el autor indica que el conjunto dev tiene 30 positivas y el de validacion 68, por lo que diferencias menores a ~0,01 no son significativas):

| Modelo | AP (dev) | AUC (dev) | AP (val) | AUC (val) |
|---|---|---|---|---|
| HistGradientBoosting | 0,880 | 0,983 | 0,795 | 0,924 |
| JEPA + cabeza (c4, lr 3e-5) | 0,874 | 0,954 | 0,807 | 0,919 |

Nota del autor: la validacion se consulto una sola vez para comparar con el ensemble, despues de elegir hiperparametros con el dev, por lo que no es un test ciego. El dataset ULB no contiene identificador de cliente, lo que elimina la ventaja potencial de un modelo de secuencias por cliente.

## Requisitos de hardware

- Inferencia en GPU o CPU: el modelo tiene arquitectura pequena (dim 128, 6 capas); no se ha publicado el numero exacto de parametros ni la VRAM estimada, pero el tamano declarado del repositorio es 0,0 GB (pesos muy ligeros).
- Entrenamiento documentado en 2x NVIDIA L40S con DDP, bf16, batch 64 por GPU y acumulacion de gradiente 2.
- Deberia caber en GPU de consumo modestas (por ejemplo RTX 3060/4060 o superiores); no se han publicado mediciones concretas de VRAM.
- Opciones de despliegue: pesos en PyTorch `.pt`, con scripts propios (`train_jepa.py`, `score_jepa.py`, `prep_ulb.py`, `convert_npz.py`, `synth_data.py`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Aproximacion | AP (val) | AUC (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jepa-fraude-ulb (Mangaba AI) | JEPA autosupervisado + cabeza | 0,807 | 0,919 | Propietaria | Hugging Face (repositorio privado) |
| HistGradientBoosting | Boosting tabular clasico | 0,795 | 0,924 | Depende de sklearn (BSD) | scikit-learn |
| jepa-sigreg-ulb (Mangaba AI) | JEPA con regularizacion sigreg | no disponible | no disponible | Propietaria | Referenciado como sustituto oficial |
| Baselines ULB publicos (MLP, XGBoost, etc.) | no disponible | no disponible | no disponible | Diversas | Kaggle / repositorios comunitarios |

## Limitaciones y advertencias

- El propio autor indica que el modelo no supera de forma consistente al baseline HistGradientBoosting; el ranking depende de la metrica (AP superior en val para JEPA, AUC superior para HGB).
- Estado experimental y legado: el modelo se mantiene unicamente como registro historico y ha sido sustituido por `jepa-sigreg-ulb`.
- El conjunto dev tiene solo 30 positivas y el de validacion 68, con lo que las diferencias menores a ~0,01 no son estadisticamente significativas.
- La validacion no es un test ciego: se consulto una vez para comparar ensemble tras elegir hiperparametros en dev.
- El dataset ULB no tiene identificador de cliente, por lo que el modelo no explota patrones por usuario; solo usa ventanas de 32 transacciones ordenadas por tiempo.
- No se ha probado con datos reales de clientes con secuencias; no hay garantia de rendimiento en produccion.
- Licencia propietaria de Mangaba AI (`mangaba-proprietary`), no apta para uso comercial sin autorizacion.
- El dataset original no se redistribuye en el repositorio; hay que acudir a `David-Egea/Creditcard-fraud-detection` y respetar su licencia original.
- Sesgos conocidos sobre el dataset ULB: fuerte desbalanceo de clases, muestra geografica y temporal (transacciones europeas de 2013), no representativa de otros mercados.
- Riesgo de alucinacion: no aplica en sentido generativo (es un clasificador tabular), pero existe riesgo de falsos positivos/negativos en deteccion de fraude dado el desbalanceo.
- Titularidad registrada a nombre del fundador de Mangaba AI (Dheiver Santos) hasta la constitucion del CNPJ.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mangaba-ai/jepa-fraude-ulb
- Modelo sustituto en la linea: https://huggingface.co/mangaba-ai/jepa-sigreg-ulb
- Coleccion "Decisao, risco e fraude": https://huggingface.co/collections/mangaba-ai/mangaba-ai-decisao-risco-e-fraude-6b0c19cc13450a8df1d30192
- Dataset ULB (mirror): https://huggingface.co/datasets/David-Egea/Creditcard-fraud-detection
- Sitio oficial Mangaba AI: https://www.mangaba.ia.br
- Organizacion en Hugging Face: https://huggingface.co/mangaba-ai
