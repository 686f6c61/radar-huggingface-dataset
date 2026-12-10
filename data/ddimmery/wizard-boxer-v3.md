# ddimmery/wizard-boxer-v3

## Resumen

Wizard Boxer v3 es un detector de texto generado por IA basado en un encoder ModernBERT-base afinado. El modelo original fue desarrollado por Benjamin Recht y esta conversion ONNX no oficial la publica el usuario ddimmery con el objetivo de ejecutar el detector directamente en el navegador mediante la libreria Loupette. El modelo resuelve una tarea de clasificacion binaria: dada una muestra de texto en ingles, devuelve una probabilidad P(AI) de que haya sido generada por un modelo de lenguaje.

La relevancia practica de esta ficha reside en que no se trata de un modelo generativo, sino de un clasificador ligero (base ModernBERT, aproximadamente 149 millones de parametros) pensado para integracion en pipelines de moderacion, verificacion editorial y deteccion de contenido sintetico. La conversion incluye pesos ONNX en fp32 y una version cuantizada a 8 bits, ademas de la cabeza lineal de clasificacion y un fichero de configuracion que describe el preprocesado y los puntos de operacion calibrados.

El modelo solo admite ingles y esta entrenado sobre pasajes de 50 palabras o mas, por lo que los textos cortos son menos fiables. Los umbrales de decision publicados permiten ajustar la tasa de falsos positivos, lo que lo hace util en entornos donde el coste de marcar texto humano como IA es alto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder ModernBERT-base con pooling medio y cabeza lineal + sigmoid |
| Parametros totales | no disponible (base ModernBERT-base, aproximadamente 149 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de 380 palabras; textos largos se puntuan en ventanas de 300 palabras con stride de 250 |
| Tipos de cuantizacion | fp32 (ONNX) y 8 bits (ONNX quantized) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (model.onnx, model_quantized.onnx), safetensors (head.safetensors), loupette.json |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT-base (Answer.AI y LightOn) afinado para clasificacion de texto. Sobre las representaciones del encoder se aplica un pooling medio sobre los tokens y una capa lineal con activacion sigmoid que produce la probabilidad P(AI). El preprocesado normaliza el texto (NFKC, correccion de guiones de particion y marcas de notas al pie procedentes de PDF, enmascarado de digitos y colapso de espacios en blanco). Los textos de mas de 380 palabras se dividen en ventanas de 300 palabras con solapamiento de 250 y se toma la segunda puntuacion mas alta como resultado final.

Los pesos no se reentrenaron en esta conversion: se parte del checkpoint `v3_r1_ft.safetensors` (SHA-256 `d742099349c81376f05446a8c0166256f52ec8e96ebdc3188cb351959a38d17c`) y se exportan con la herramienta `tools/export.py` de Loupette. Segun la model card, las puntuaciones ONNX y PyTorch coinciden con un error maximo de 1e-9. El modelo se entreno sobre pasajes en ingles de 50 palabras o mas; no se detalla en la informacion disponible el volumen de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Deteccion de texto generado por IA en ingles mediante clasificacion binaria con salida de probabilidad.
- Puntuacion por ventanas deslizantes para documentos largos (mas de 380 palabras).
- Ajuste del umbral de decision segun la tasa de falsos positivos objetivo: `fpr_0.001` = 0.87391 (por defecto), `fpr_0.0001` = 0.99909, `thr_0.5` = 0.5.
- Ejecucion en navegador mediante transformers.js y ONNX Runtime Web (libreria Loupette).
- Preprocesado integrado para texto extraido de PDF (correccion de guiones y notas al pie).
- No soporta generacion de texto, tool calling, agentes ni capacidades multimodales.

## Casos de uso

- Moderacion de contenido en plataformas: el clasificador puede marcar articulos o comentarios sospechosos de ser generados por IA antes de la revision humana, usando el umbral `fpr_0.001` para mantener baja la tasa de falsos positivos.
- Verificacion editorial en medios: integrado en el flujo de publicacion, puntua borradores de mas de 50 palabras y alerta al editor cuando la probabilidad supera el umbral calibrado.
- Deteccion en el navegador sin servidor: al ejecutarse con transformers.js y ONNX, permite analizar texto localmente en una extension o web, sin enviar el contenido a un backend.
- Analisis de corpus academicos: procesa documentos largos por ventanas de 300 palabras y permite estimar la proporcion de pasajes sinteticos en un PDF o repositorio.
- Filtrado de datasets de entrenamiento: descarta muestras con alta probabilidad de ser generadas por IA antes de usarlas en el entrenamiento de otros modelos.
- Auditoria de contenido en foros y redes: clasificacion por lotes de publicaciones en ingles para detectar campanas de spam generado automaticamente.
- Investigacion sobre deteccion de IA: punto de comparacion reproducible en formato ONNX para experimentos de robustez y calibracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente referencia las evaluaciones del autor original (tasas de error reportadas en el README de upstream) y los puntos de operacion calibrados, sin cifras de MMLU, HumanEval, GSM8K ni metricas comparativas.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en fp32 para el encoder base (aproximadamente 149 M de parametros); la version de 8 bits reduce el peso a la mitad aproximadamente.
- GPU recomendadas: no requiere GPU dedicada; puede ejecutarse en CPU. En GPU, cualquier tarjeta con 2 GB o mas es suficiente (GTX 1650, RTX 3050, RTX 4090, A100, H100).
- Cabe en cualquier GPU de consumo e incluso en moviles y navegadores mediante ONNX Runtime Web.
- Opciones de despliegue: transformers.js (navegador), ONNX Runtime (Python, C++, JS), Loupette; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wizard Boxer v3 (esta conversion) | aprox. 149 M (base ModernBERT) | ventanas de 300 palabras | Deteccion de texto IA (en) | Apache 2.0 | ONNX en HF |
| Wizard Boxer v3 original (Benjamin Recht) | aprox. 149 M | ventanas de 300 palabras | Deteccion de texto IA (en) | Apache 2.0 | safetensors en GitHub |
| ModernBERT-base | aprox. 149 M | 8192 tokens | Encoder general | Apache 2.0 | HF |
| Detectores comerciales (p. ej. GPTZero) | no disponible | no disponible | Deteccion de texto IA | propietaria | API |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo admite ingles; el rendimiento en otros idiomas no esta evaluado.
- Entrenado sobre pasajes de 50 palabras o mas: los textos cortos producen puntuaciones menos fiables.
- La version cuantizada a 8 bits puede desplazar sustancialmente las puntuaciones; para comparar contra umbrales calibrados debe usarse fp32.
- Riesgo de falsos positivos y negativos inherente a la deteccion de texto IA; los umbrales publicados proceden de las evaluaciones del autor original y pueden no generalizar a otros dominios.
- Conversion no oficial: no esta afiliada ni respaldada por el autor original del modelo.
- Posible sesgo hacia el estilo y los generadores presentes en el corpus de entrenamiento; no se documentan analisis de sesgo en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de atribucion y el fichero NOTICE del proyecto upstream.
- No es un modelo generativo: no debe usarse para producir texto, razonar ni ejecutar herramientas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ddimmery/wizard-boxer-v3
- Repositorio original de Wizard Boxer: https://github.com/benjamin-recht/wizard-boxer
- Release v0.3.1 del modelo original: https://github.com/benjamin-recht/wizard-boxer/releases/tag/v0.3.1
- Libreria Loupette: https://github.com/ddimmery/loupette
- Modelo base ModernBERT-base: https://huggingface.co/answerdotai/ModernBERT-base
