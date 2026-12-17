# mangaba-ai/jepa-fraude-ulb-weights

## Resumen

`mangaba-ai/jepa-fraude-ulb-weights` es un conjunto de pesos publicado por Mangaba AI que combina un encoder JEPA (arquitectura de prediccion auto-supervisada tipo Transformer) con un clasificador HistGradientBoosting (HGB) de scikit-learn para deteccion de fraude en transacciones tabulares. El modelo trabaja sobre ventanas de 32 transacciones consecutivas del dataset publico ULB (Credit Card Fraud Detection), usando una division temporal 70/10/20.

El blend por ranks con peso 0,25 para el JEPA y 0,75 para el HGB obtiene una precision media (AP) de validacion de 0,8087 y un AUC de 0,9292, frente a 0,7952 de AP y 0,9240 de AUC del HGB solo. La mejora es pequena (+0,013 de AP) y, segun el propio autor, no es estadisticamente significativa (IC 95% por bootstrap pareado de -0,010 a +0,045).

Es relevante como ejemplo de aplicacion de JEPA a datos tabulares y de series temporales financieras, pero su utilidad practica esta limitada: los pesos son publicos mientras que el codigo de inferencia, el preprocesamiento y los scripts de entrenamiento son privados, y la licencia es propietaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Transformer pre-norm (JEPA) + HistGradientBoosting (scikit-learn) en blend por ranks |
| Parametros totales | No disponible (configuracion JEPA: 8 capas, dimension 192, 4 cabezas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de 32 transacciones consecutivas |
| Tipos de cuantizacion | No disponible (pesos PyTorch en punto flotante, sin cuantizaciones publicadas) |
| Idiomas soportados | No disponible (modelo tabular, no linguistico) |
| Licencia | Propietaria (`mangaba-proprietary`, `license: other`) |
| Formato de pesos | PyTorch (`.pt`, 6 sementes) y pickle de scikit-learn (`.pkl`, 5 sementes HGB) |

## Arquitectura y entrenamiento

El componente JEPA es un encoder Transformer pre-norm con 8 capas, dimension 192 y 4 cabezas de atencion. Sobre las posiciones mascaradas se aplica un predictor de 2 capas con objetivo EMA (media movil exponencial) y terminos de varianza y covarianza tipo VICReg para evitar el colapso de representaciones. El preentrenamiento se realizo con mascara 0,456, EMA inicial 0,9966, peso de covarianza 0,015, learning rate 1,28e-4 y 1500 pasos. El fine-tune usa BCE con peso de clase, learning rate de encoder 8,95e-5 y de cabeza 1e-3, 6 epocas, con seleccion por AP en el conjunto de desarrollo y una cabeza que agrega la media y el maximo de los embeddings validos.

El componente HGB se entrena solo con el conjunto de entrenamiento usando cinco sementes y features agregadas por ventana (media, desvio, maximo y minimo). El blend final combina las probabilidades del ensemble de 6 sementes JEPA y las del HGB mediante un blend por ranks con peso 0,25 para el JEPA, fijado antes de la evaluacion de validacion. No se especifica el numero de tokens de entrenamiento (no aplica en sentido linguistico) ni la composicion detallada del dataset mas alla del ULB publico.

## Capacidades

- Clasificacion binaria de fraude sobre ventanas de 32 transacciones tabulares consecutivas.
- Aprendizaje auto-supervisado de representaciones (JEPA) sobre series tabulares, con objetivo EMA y regularizacion VICReg.
- Blend por ranks con un modelo de gradient boosting para combinar puntuaciones de dos familias distintas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no aplica.
- Capacidades multilingues: no aplica (modelo tabular).
- Capacidades especiales: no se documentan modos de pensamiento, vision ni audio.

## Casos de uso

- Deteccion de fraude en tarjetas de credito sobre datos transaccionales tabulares: el modelo clasifica ventanas de 32 transacciones y puede integrarse como scorer en un pipeline de autorizacion, aunque la falta de codigo de inferencia obliga a solicitar acceso a los mantenedores.
- Investigacion comparativa de JEPA en datos tabulares: los pesos permiten reproducir el protocolo descrito (8 capas, dimension 192, 4 cabezas) y evaluar si el enfoque auto-supervisado aporta frente a gradient boosting en otros datasets financieros.
- Baseline de referencia para modelos de fraude: el HGB incluido (5 sementes, features media/desvio/maximo/minimo por ventana) sirve como linea base solida para comparar nuevos enfoques en el mismo esquema de ventanas.
- Estudio de calibracion y ranking: al ser un blend por ranks dependiente del lote, es util para analizar tecnicas de combinacion de modelos y sus efectos sobre AP y AUC.
- Prototipado en entornos de investigacion con datos ULB: el dataset es publico y el modelo esta pensado para ese esquema, por lo que puede usarse en validaciones academicas con division temporal 70/10/20.
- Evaluacion de riesgos de modelos propietarios: como caso de estudio de licencias restrictivas y publicacion parcial de artefactos (pesos sin codigo), util para equipos que evaluan modelos open source frente a propietarios.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el dataset ULB (`David-Egea/Creditcard-fraud-detection`), division temporal 70/10/20 y ventanas de 32 transacciones:

| Modelo | AP dev | AUC dev | AP val | AUC val |
|---|---|---|---|---|
| HGB (5 sementes, entrenamiento) | 0,8798 | 0,9827 | 0,7952 | 0,9240 |
| JEPA, ensemble de 6 sementes | 0,8776 | 0,9524 | 0,8194 | 0,9228 |
| Blend 0,25 JEPA + 0,75 HGB | 0,8854 | 0,9817 | 0,8087 | 0,9292 |

Caveats declarados por el autor: la diferencia de AP del blend frente al HGB en validacion (+0,013) tiene IC 95% por bootstrap pareado de -0,010 a +0,045, que incluye cero; el conjunto de desarrollo se uso para elegir la configuracion del JEPA y la validacion se consulto antes de la evaluacion final; el conjunto de desarrollo tiene 30 positivos y el de validacion 68, por lo que diferencias por debajo de 0,01 de AP no son fiables; en AUC de desarrollo el blend queda ligeramente por debajo del HGB (0,9817 frente a 0,9827); y el blend por ranks depende del lote, sin probabilidades calibradas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 8 capas, dimension 192 y 4 cabezas, el encoder JEPA es pequeno (del orden de decenas de millones de parametros como maximo) y cabe con holgura en cualquier GPU consumer; el HGB en scikit-learn se ejecuta en CPU.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente para el encoder JEPA; el HGB no requiere GPU.
- Cabe en GPU consumer: si, previsiblemente en tarjetas como RTX 3060, RTX 4070 o superiores, aunque no hay mediciones publicadas.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. El artefacto es un `.pt` de PyTorch mas un `.pkl` de scikit-learn, y el codigo de inferencia es privado, por lo que el despliegue directo no es posible sin acceso a los mantenedores.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | AP val (ULB) | AUC val (ULB) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| mangaba-ai/jepa-fraude-ulb-weights (blend) | No disponible (JEPA 8x192x4 + HGB) | 32 transacciones | 0,8087 | 0,9292 | Propietaria | Pesos publicos, codigo privado |
| HGB (5 sementes, incluido en el repo) | No aplica (scikit-learn) | Features por ventana de 32 | 0,7952 | 0,9240 | Propietaria (mismo repo) | Pesos `.pkl` publicos, codigo privado |
| JEPA, ensemble de 6 sementes (incluido) | No disponible | 32 transacciones | 0,8194 | 0,9228 | Propietaria (mismo repo) | Pesos `.pt` publicos, codigo privado |

No se dispone de informacion sobre otros modelos comparables de deteccion de fraude publicados en el mismo esquema de ventanas y dataset; los unicos puntos de comparacion documentados son los propios componentes del blend.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos, pero el entrenamiento se limita a un unico dataset publico (ULB) con desbalance extremo y solo 30 y 68 positivos en desarrollo y validacion respectivamente.
- Riesgo de alucinacion: no aplica en sentido linguistico, pero si existe riesgo de sobreajuste y de falsas confianzas por la falta de calibracion de las puntuaciones del blend.
- Limitaciones de contexto o idioma: la ventana es fija de 32 transacciones y el ULB no tiene ID de cliente, por lo que no se evaluan modelos de secuencia por cliente, que segun el autor es la aplicacion mas relevante en produccion.
- Restricciones de licencia para uso comercial: licencia propietaria (`mangaba-proprietary`) de Mangaba AI; el uso o la reproduccion requieren solicitar acceso a los mantenedores. La titularidad esta registrada a nombre del fundador, Dheiver Santos, hasta la constitucion de la empresa.
- Caveats para produccion: el resultado proviene de un unico dataset con ventanas construidas artificialmente, no se ha probado en datos reales de clientes, la ventaja sobre el HGB es pequena y no confirmada estadisticamente, y sin el codigo de inferencia y preprocesamiento los archivos no son ejecutables de forma directa. El dataset ULB no se redistribuye y debe usarse con su licencia original.

## Enlaces

- Hugging Face: https://huggingface.co/mangaba-ai/jepa-fraude-ulb-weights
- Dataset ULB (espejo): https://huggingface.co/datasets/David-Egea/Creditcard-fraud-detection
- Sitio de Mangaba AI: https://mangaba.ia.br
- Licencia: archivo `LICENSE` en el repositorio de Hugging Face (no se proporciona URL directa)
- Paper o blog adicional: no disponible en la informacion proporcionada
