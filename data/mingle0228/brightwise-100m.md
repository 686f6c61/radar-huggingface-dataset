# Mingle0228/BrightWise-100M

## Resumen

BrightWise-100M es un modelo de prediccion probabilistica de series temporales de 100.082.976 parametros, desarrollado por el autor Mingle0228 sobre la implementacion Simons de Abel AI Lab. Resuelve el problema de la previsión multi-horizonte con incertidumbre cuantificada: en lugar de devolver una unica trayectoria futura, emite 9 cuantiles por paso temporal, lo que permite construir intervalos de prediccion y alimentar decisiones de planificacion con aversion al riesgo.

El modelo se ha entrenado desde cero, sin inicializacion a partir de un modelo de lenguaje, con 12 capas, anchura de 768, 12 cabezas de atencion y un tamaño de parche de 32 pasos, lo que le permite manejar hasta 32.768 pasos historicos de contexto. Es relevante ahora porque propone un punto intermedio, de coste reducido y de ~0,4 GB de pesos, dentro de la familia de modelos fundacionales de series temporales, con un bucle de entrenamiento reproducible y resultados de holdout internos publicados que comparan frente a un baseline de persistencia.

La ficha se basa unicamente en la informacion disponible en el Hub y en la model card; no hay datos publicados sobre licencia del modelo, idiomas ni benchmarks externos estandarizados como MMLU o HumanEval, que no aplican a este tipo de modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Simons, orientada a series temporales con tokenizacion por parches (patch length 32); 12 capas, anchura 768, 12 cabezas |
| Parametros totales | 100.082.976 |
| Parametros activos | No es un modelo MoE; no aplica |
| Longitud de contexto | Hasta 32.768 pasos historicos de entrada; horizontes de prediccion variables (ejemplos en la model card: 96, 128, 144) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo numerico de series temporales) |
| Licencia | No disponible en los metadatos del Hub; la model card indica que el release incluye la licencia Apache 2.0 y los avisos del codigo de Simons, y que las fuentes de datos conservan sus propios terminos |
| Formato de pesos | safetensors (repositorio de 0.4 GB) |

## Arquitectura y entrenamiento

BrightWise-100M es un modelo de series temporales univariado o multivariado de tipo transformer, entrenado con la implementacion Simons de Abel AI Lab. La configuracion declarada es de 12 capas, anchura oculta de 768, 12 cabezas de atencion y tamaño de parche de 32; la salida es probabilistica, con 9 cuantiles por horizonte predicido. No es un MoE ni un modelo hibrido SSM: la model card no menciona mecanismos de estado recurrente, decodificacion especulativa ni atencion lineal. Tampoco se detalla si la atencion es completa o deslizante; el limite de 32.768 pasos de historial sugiere una ventana amplia, pero no se especifica la estrategia exacta de enmascarado.

El entrenamiento se realizo en una unica GPU A100, en cinco segmentos, con 94.750 actualizaciones del optimizador. El plan de datos arranca con datos sinteticos y continua con un entrenamiento mixto sobre un subconjunto seleccionado de Simons-Pretrain (dataset abel-lab/Simons-Pretrain) y cuatro fuentes de UCI. El release final es la media de los dos ultimos checkpoints con pesos iguales. No se documenta en la informacion disponible el regimen de ajuste fino (RLHF, DPO ni recompensas) ni el numero total de tokens de entrenamiento.

## Capacidades

- Prediccion probabilistica de series temporales multi-horizonte mediante 9 cuantiles por paso, lo que permite calcular medianas e intervalos de prediccion.
- Manejo de historiales de hasta 32.768 pasos, adecuado para series con estacionalidad diaria, semanal o anual.
- Tokenizacion por parches de 32 pasos, lo que reduce la longitud efectiva de secuencia del transformer.
- Inferencia sobre CPU segun el ejemplo de la model card, y sobre GPU mediante PyTorch.
- Prediccion de series periodicas: el ejemplo oficial usa una funcion seno con periodo de 144 pasos y horizonte de 96.
- No dispone de generacion de texto, razonamiento simbolico, codigo, vision ni audio.
- No se documenta soporte de tool calling, function calling ni uso como agente.
- Las capacidades multilingues no aplican por su naturaleza numerica.

## Casos de uso

- Gestion de energia y demanda electrica: el modelo acepta hasta 32.768 pasos de historial, suficiente para modelar estacionalidad diaria y anual, y los 9 cuantiles permiten dimensionar reservas con escenarios de cola (cuantiles extremos) en lugar de una unica prediccion puntual.
- Mantenimiento predictivo industrial: sobre series de sensores tomadas a intervalos regulares, la mediana del cuantil central actua como prediccion esperada y los cuantiles altos avisan de desviaciones, lo que sirve para programar inspecciones antes de fallo.
- Planificacion de aforo y ocupacion en transporte o espacios publicos: con horizontes de 96 a 144 pasos y datos de cortes horarios, el modelo puede alimentar politicas de asignacion de personal usando intervalos en lugar de valores esperados.
- Prediccion de caudales o variables medioambientales: el ejemplo de holdout sobre UCI 374 y UCI 849 indica un MAE muy inferior al de persistencia, por lo que es util en alertas tempranas sobre datos con ruido y estacionalidad fuerte.
- Control y relleno de datos faltantes en series de negocio: los cuantiles permiten sustituir huecos con una estimacion central y reportar la incertidumbre asociada, sin necesidad de modelos separados.
- Evaluacion de estrategias de trading o inventario: el modelo trabaja sobre series numericas arbitrarias, por lo que puede integrarse en backtests como generador de escenarios internos, siempre con evaluacion local previa sobre los datos propios.
- Prototipado y experimentacion en investigacion: al ser un checkpoint de ~0,4 GB con inferencia en CPU documentada, es viable como baseline de modelos fundacionales de series temporales en entornos sin GPU dedicada.

## Benchmarks y rendimiento

Los unicos resultados publicados provienen de particiones de holdout internas con fuentes compartidas con el entrenamiento. La baseline de comparacion repite la ultima observacion observada (persistencia); el MAE se agrega sobre los canales objetivo de cada fuente. Valores menores son mejores.

| Dataset UCI | Ventanas | Horizonte | MAE mediana | MAE persistencia | MAE relativa |
|---|---:|---:|---:|---:|---:|
| 374 | 14 | 144 | 39.328 | 141.27 | 0.2784 |
| 849 | 42 | 144 | 431.07 | 4419.1 | 0.0975 |
| 322 | 320 | 96 | 12.221 | 47.117 | 0.2594 |
| 447 | 1547 | 128 | 0.23649 | 0.29095 | 0.8128 |

MAE relativa macro: 0.3620. La model card advierte de que estas particiones cronologicas o de ciclo comparten fuentes con el entrenamiento y por tanto no acreditan generalizacion zero-shot a nuevos dominios o dispositivos. Se remite a evaluation.json para cobertura de intervalos y pinball loss.

No se han publicado resultados de benchmarks en la informacion disponible para metricas estandar de modelos de lenguaje ni para suites publicas de forecasting como GIFT-Eval, Monash o M3.

## Requisitos de hardware

- VRAM estimada en FP32: aproximadamente 0,4 GB solo de pesos mas activaciones, dependiendo de la longitud de secuencia; en BF16/FP16 es previsible reducir el peso a unos 0,2 GB, aunque no hay cuantizaciones documentadas.
- GPU recomendadas: la model card confirma entrenamiento en una A100; para inferencia no se especifican modelos GPU concretos. Cualquier GPU con mas de 2-4 GB de memoria deberia ser suficiente en BF16, y en practica el modelo cabe sin problemas en cualquier consumer GPU moderna (RTX 3060, RTX 4070, RTX 4090).
- Inferencia en CPU documentada en el propio ejemplo de la model card mediante `Simons.from_pretrained(..., device="cpu")`, lo que lo hace apto para entornos sin acelerador.
- Opciones de despliegue: libreria `simons` (libreria declarada en el Hub) y el repositorio de codigo asociado, ejecutado con `PYTHONPATH=vendor/simons/src`. No hay informacion sobre soporte en vLLM, llama.cpp, Ollama o TGI, que estan orientados a modelos de lenguaje y no a este tipo de señal.
- Latencia y throughput no disponibles; dependen fuertemente de la longitud de la ventana de entrada (hasta 32.768 pasos) y del horizonte predicido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Observaciones |
|---|---|---|---|---|---|
| BrightWise-100M | 100.082.976 | Hasta 32.768 pasos | Forecasting probabilistico (9 cuantiles) | No disponible en el Hub; el release declara Apache 2.0 para el codigo de Simons | Entrenado desde cero, holdouts internos, 0.4 GB |
| Baseline de persistencia | No aplica | No aplica | Forecasting puntual | No aplica | Referencia usada en la model card; BrightWise la mejora con MAE relativa macro de 0.3620 |
| Otros modelos de la libreria Simons | No disponible | No disponible | Forecasting | No disponible | El autor remite a la implementacion Simons de Abel AI Lab, pero no se aportan cifras de modelos comparables |

No se dispone en la informacion proporcionada de comparaciones con otros modelos fundacionales de series temporales, por lo que la tabla se limita a las referencias citadas por el autor.

## Limitaciones y advertencias

- Sesgos no documentados: la model card no reporta analisis de sesgos, aunque las series de UCI y Simons-Pretrain condicionan el dominio cubierto.
- Riesgo de alucinacion no aplica en el sentido textual, pero si existe riesgo de predicciones poco fiables fuera de la distribucion de entrenamiento: el propio autor advierte de que los holdouts internos comparten fuentes con el entrenamiento y no prueban generalizacion zero-shot a nuevos dominios o dispositivos.
- El dataset UCI 447 muestra una mejora modesta frente a persistencia (MAE relativa 0.8128), lo que indica que el margen sobre el baseline es muy dependiente del dominio y del horizonte.
- Longitud de contexto: el limite de 32.768 pasos es amplio pero finito; no se documenta el comportamiento con canales exogenos, valores atipicos extremos o huecos extensos.
- Licencia: los metadatos del Hub no indican licencia, lo que impide asumir permisos de uso comercial solo a partir de la ficha; el autor aclara que la licencia Apache 2.0 y los avisos acompañan al codigo de Simons, y que las fuentes de datos conservan sus propios terminos. Verificar antes de uso en produccion.
- Falta de documentacion de cuantizacion, de metricas de cobertura de intervalos publicadas fuera de evaluation.json y de pruebas en horizontes muy largos.
- La integracion exige ejecutar desde el repositorio con `PYTHONPATH=vendor/simons/src`, lo que añade friccion frente a librerias de inferencia estandar.
- No se ha publicado informacion sobre rendimiento en GPUs de consumo ni cifras de latencia y throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mingle0228/BrightWise-100M
- Repositorio de codigo y receta: https://github.com/YimingWangMingle/Chaozhi-Brightwise-FM
- Implementacion Simons (Abel AI Lab): https://github.com/Abel-ai-lab/Simons
- Dataset de preentrenamiento: https://huggingface.co/datasets/abel-lab/Simons-Pretrain
- Ficha de atribucion de datos (SOURCES.md): https://huggingface.co/Mingle0228/BrightWise-100M/blob/main/SOURCES.md
- Resultados de evaluacion (evaluation.json): https://huggingface.co/Mingle0228/BrightWise-100M/blob/main/evaluation.json
