# GlucoseDao/glumind-global-h12

## Resumen

GluMind Global H12 es un modelo de prediccion de glucosa en sangre a partir de datos de monitorizacion continua de glucosa (CGM), frecuencia cardiaca y recuento de pasos. Lo desarrolla GlucoseDao y se publica bajo licencia Apache 2.0 en Hugging Face. El modelo aborda un problema concreto en el ambito de la diabetes: anticipar el valor de glucosa una hora hacia delante (12 pasos de 5 minutos) para permitir intervenciones tempranas, alertas y ajustes de tratamiento.

Tecnicamente es un transformer encoder de dimension muy reducida (d_model de 32, 4 cabezas de atencion, 3 bloques y 128 unidades en la capa feed-forward) entrenado en modo "global", es decir, con un unico modelo compartido entre pacientes en lugar de un modelo por sujeto. La ventana de entrada es de 80 pasos (400 minutos de historial) y el horizonte de prediccion es de 12 pasos (60 minutos).

Es relevante por su enfoque ligero y desplegable en entornos con recursos limitados, y por publicar metricas de validacion y test (MAE en torno a 11,7 mg/dL en test), lo que facilita una evaluacion rapida frente a alternativas mas pesadas. El repositorio tiene un tamano practicamente nulo (0.0 GB), lo que sugiere pesos de muy pocos parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (pytorch) |
| Parametros totales | no disponible (d_model 32, 3 bloques, ff_units 128; repo 0.0 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 80 pasos de entrada (400 min a 5 min/paso); horizonte de 12 pasos (60 min) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de series temporales) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch state dict (`best_model.pt`) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder con d_model de 32, 4 cabezas de atencion, 3 bloques y 128 unidades feed-forward, con dropout de 0.1. Recibe como entrada una secuencia de 80 pasos temporales (cada paso de 5 minutos, es decir, 400 minutos de historial) construida a partir de lecturas de CGM, frecuencia cardiaca y recuento de pasos, y produce 12 valores de glucosa futura (horizonte de 60 minutos). El entrenamiento se realizo en modo "global" con esquema de particion "classic", alcanzando la mejor epoca en la 26 con una perdida de validacion de 0.0015516681092495107.

La model card no detalla el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o ajuste fino supervisado adicional. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal; el diseno apunta a un modelo compacto orientado a inferencia de bajo coste. Los metadatos de entrenamiento se distribuyen en `tuning_meta.json`, `best_info.json` y `tuning.txt`, que podrian contener informacion adicional sobre estadisticas del dataset.

## Capacidades

- Prediccion de glucosa a 60 minutos vista (12 pasos de 5 minutos) a partir de historial CGM.
- Integracion de senales multimodales: glucosa, frecuencia cardiaca y recuento de pasos.
- Modelo global: un unico conjunto de pesos aplicable a multiples pacientes, sin reentrenamiento por sujeto.
- Inferencia sobre series temporales con ventana fija de 80 pasos.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Alertas de hipoglucemia anticipada: el modelo predice la glucosa a 60 minutos y puede disparar avisos cuando el valor proyectado cae por debajo de un umbral, dando margen al paciente para actuar.
- Ajuste de dosis de insulina asistido: la prediccion a una hora permite a sistemas de soporte a la decision sugerir ajustes de bolo o basal con antelacion, siempre bajo supervision clinica.
- Paneles de monitorizacion para cuidadores: integrado en una app, el modelo proyecta la curva de glucosa y permite a familiares anticipar episodios en pacientes dependientes.
- Analisis retrospectivo de datos CGM: el modelo puede ejecutarse sobre historicos para evaluar la calidad del control glucemico y detectar patrones de riesgo.
- Investigacion en series temporales sanitarias: su tamano reducido lo hace util como baseline ligero en estudios comparativos de prediccion glucemica.
- Despliegue en dispositivos con recursos limitados: al ser un transformer de dimension muy pequena, puede ejecutarse en moviles o dispositivos embebidos junto al sensor CGM, sin depender de la nube.
- Sistemas de páncreas artificial hibrido (investigacion): como componente de prediccion dentro de bucles de control que ajustan la infusion de insulina.

## Benchmarks y rendimiento

Metricas publicadas en la model card sobre validacion y test (MAE, RMSE y MARD):

| Conjunto | MAE | RMSE | MARD |
|---|---|---|---|
| Validacion (overall) | 11.433954238891602 | 17.869876861572266 | 8.46254825592041 |
| Test (overall) | 11.698744773864746 | 18.456811904907227 | 8.520216941833496 |

No se han publicado comparaciones con otros modelos en la informacion disponible. Las unidades de MAE y RMSE se asumen en mg/dL segun la convencion habitual en prediccion glucemica, aunque la model card no lo explicita.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con d_model 32 y 3 bloques, el modelo cabe holgadamente en cualquier GPU consumer (menos de 1 GB en la mayoria de configuraciones).
- GPU recomendadas: no requiere GPU dedicada; cualquier GPU moderna (RTX 3060 o superior) es mas que suficiente. Tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier modelo, e incluso en dispositivos embebidos.
- Opciones de despliegue: PyTorch nativo (los pesos son un state dict); los scripts del autor usan `uv run` con `download_from_huggingface.py` y `evaluate_glumind.py`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia de milisegundos en CPU y microsegundos en GPU.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. La model card no referencia alternativas ni publica comparaciones. Se indica "no disponible".

## Limitaciones y advertencias

- Modelo de investigacion: no esta validado clinicamente ni debe usarse como unico criterio para decisiones terapeuticas.
- Riesgo de error en prediccion: un MAE de ~11,7 mg/dL en test implica desviaciones que pueden ser clinicamente relevantes en rangos de hipoglucemia o hiperglucemia.
- Sin documentacion sobre sesgos: no se especifica la demografia de los pacientes de entrenamiento, por lo que el rendimiento puede degradarse en poblaciones no representadas.
- Dependencia de la calidad de las senales de entrada: requiere CGM, frecuencia cardiaca y pasos alineados temporalmente; entradas ruidosas o ausentes degradan la prediccion.
- Ventana de contexto fija de 80 pasos: no admite historiales mas largos sin reingenieria.
- Sin soporte de texto ni multilingue: no es un modelo de lenguaje.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Repositorio con muy pocas descargas y sin comunidad: no hay evidencia de validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/GlucoseDao/glumind-global-h12
