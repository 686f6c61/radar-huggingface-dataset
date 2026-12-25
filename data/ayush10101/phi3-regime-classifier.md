# Ayush10101/phi3-regime-classifier

## Resumen

Phi-3-regime-classifier (repositorio `Ayush10101/phi3-regime-classifier`) es un ajuste fino mediante QLoRA sobre `microsoft/Phi-3-mini-4k-instruct` desarrollado por el usuario Ayush10101, cuyo objetivo es clasificar una instantanea numerica de mercado en una de tres etiquetas: `bull`, `bear` o `sideways`. El proyecto se presenta explicitamente como un experimento de aprendizaje dentro de la iniciativa MarketPulse y no como un sistema utilizable en produccion.

El modelo parte de Phi-3-mini, un transformer de aproximadamente 3.800 millones de parametros con ventana de contexto de 4.096 tokens, y anade adaptadores LoRA de rango 16 sobre las proyecciones `o_proj` y `down_proj` del bloque de atencion y del MLP. Los pesos se distribuyen cuantizados en 4 bits con bitsandbytes y el repositorio ocupa 2,7 GB.

Su relevancia no reside en el rendimiento predictivo sino en su valor como caso documentado de fallo metodologico: el propio autor reporta que el modelo acierta el 33,0 % en 300 filas retenidas frente al 33,3 % esperado por azar en tres clases balanceadas. La model card incluye un aviso explicito de que no debe usarse para operar ni invertir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Phi-3-mini) con adaptadores LoRA (QLoRA), pesos cuantizados en 4 bits NF4 con doble cuantizacion |
| Parametros totales | No disponible de forma verificada; el recuento de parametros del repositorio figura como no verificado y no debe inferirse del tamano de pesos |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (segun el identificador del modelo base `Phi-3-mini-4k-instruct`; no se especifica si el ajuste modifica este valor) |
| Tipos de cuantizacion | 4 bits NF4 con doble cuantizacion (bitsandbytes); no se distribuyen versiones GGUF ni GPTQ publicadas |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers, con `custom_code`) |
| Modelo base | `microsoft/Phi-3-mini-4k-instruct` (variante cuantizada) |
| Antecedentes de libreria | transformers 4.45.2, peft 0.13.2 |
| Tamano del repositorio | 2,7 GB |
| Etiquetas de tarea | `bull`, `bear`, `sideways` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Phi-3-mini-instruct: un transformer decoder-only denso con atencion causal de ventana 4.096 tokens. Sobre el se aplico un ajuste QLoRA: cuantizacion 4 bits NF4 con doble cuantizacion, computo en float16 y entrenamiento en fp16. Los adaptadores LoRA tienen rango 16, alpha 32 y dropout 0,05, y se adjuntaron unicamente a `o_proj` y `down_proj`. El autor advierte que otros nombres de modulo objetivo solicitados no existen en Phi-3, que utiliza `qkv_proj` y `gate_up_proj`, por lo que la cobertura efectiva de LoRA es parcial.

El entrenamiento se realizo durante 2 epocas, 954 pasos, con tamano de lote efectivo 16, tasa de aprendizaje 2e-4 y planificador coseno, en una GPU T4 de Google Colab con una duracion aproximada de 78 minutos. Los datos provienen de precios diarios de Yahoo Finance via yfinance de cinco anos para AAPL, MSFT, NVDA, GOOGL, TSLA, SPY, BTC-USD y ETH-USD: 10.864 filas subsampleadas a 8.490 (2.830 por clase) con una particion aleatoria de 7.641 de entrenamiento y 849 de prueba. Las caracteristicas de entrada son ticker, retorno a 5 dias, retorno a 20 dias, volatilidad a 20 dias, RSI(14) y sentimiento a 24 h (siempre 0,0 en entrenamiento). La etiqueta se deriva de las 20 filas de precio posteriores: `bull` si el retorno futuro es +5 % o superior, `bear` si es -5 % o inferior y `sideways` en el resto. La perdida se calculo sobre el prompt completo (unos 117 tokens), lo que reduce el peso de la unica ficha de etiqueta. No se documenta RLHF ni DPO.

## Capacidades

- Generacion de texto en ingles con el formato conversacional heredado de Phi-3-mini-instruct.
- Clasificacion de una instantanea numerica de mercado en las tres etiquetas `bull`, `bear` y `sideways` mediante una unica palabra como respuesta.
- Seguimiento de plantillas de prompt especificas que incluyen ticker, retornos, volatilidad, RSI y sentimiento.
- Capacidad conversacional heredada del modelo base (etiqueta `conversational` en el repositorio).
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes, vision ni audio especificas del ajuste.
- No se documenta modo de razonamiento ni etiquetas think en la model card.

## Casos de uso

Cabe senalar que el propio autor desaconseja el uso en produccion y que el modelo se comporta a nivel de azar, por lo que los casos siguientes se plantean como usos educativos o de investigacion, no comerciales.

- Docencia y aprendizaje sobre QLoRA: el repositorio sirve como ejemplo completo y reproducible de cuantizacion 4 bits NF4, configuracion de LoRA con peft y entrenamiento en una GPU T4 de Colab, con hiperparametros y tiempos documentados.
- Analisis de metodologia de evaluacion: el caso ilustra de forma practica como una fuga de datos por ventanas solapadas infla la exactitud de un modelo de arboles (46,6 % con particion aleatoria frente a 33,9 % con particion solo futura) y por que una particion temporal es obligatoria en series financieras.
- Auditoria de ajustes fine-tuning fallidos: el autor enumera tres causas plausibles (poder predictivo casi nulo de las caracteristicas, perdida calculada sobre todo el prompt y cobertura parcial de LoRA), lo que permite usar la ficha como lista de comprobacion en revisiones internas.
- Pruebas de infraestructura de inferencia: al ser un modelo transformers con pesos safetensors en 4 bits y `custom_code`, puede utilizarse para validar pipelines de text-generation-inference y endpoints compatibles sin exponer datos reales.
- Estudio del desequilibrio de predicciones: el modelo predijo 149 `bull`, 147 `bear` y solo 4 `sideways` frente a 97, 101 y 102 reales, lo que resulta un caso claro para practicar diagnostico de matrices de confusion y calibracion de clases.
- Generacion de datos sinteticos de ejemplo: puede emplearse para producir salidas de formato etiqueta unica que alimenten pruebas unitarias de procesadores de texto en proyectos financieros, siempre con fines de prueba y no de senal.

## Benchmarks y rendimiento

| Evaluacion | Resultado |
|---|---|
| Modelo ajustado, 300 filas retenidas | 33,0 % |
| Modelo ajustado, 150 filas de entrenamiento | 30,0 % |
| Arboles con boosting de gradiente, particion aleatoria (exactitud balanceada) | 46,6 % |
| Arboles con boosting de gradiente, particion solo futura (exactitud balanceada) | 33,9 % |
| Distribucion de predicciones en 300 filas retenidas | 149 `bull`, 147 `bear`, 4 `sideways` (reales: 97, 101, 102) |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las cifras anteriores corresponden a la tarea especifica de clasificacion de regimen de mercado y muestran un rendimiento compatible con el azar en tres clases balanceadas.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos se guardan en 4 bits con bitsandbytes y el repositorio ocupa 2,7 GB; se requiere una GPU con soporte CUDA, ya que la cuantizacion bitsandbytes no funciona en CPU de forma practica.
- GPU recomendadas: el ajuste se realizo en una T4 de Google Colab; para inferencia son adecuadas GPU con al menos 8 GB de VRAM compatibles con CUDA, como T4, RTX 3060/4070 o superiores. No se proporcionan medidas de consumo de memoria en la model card.
- GPU de consumo: si cabe en GPU de consumo con 8 GB o mas, siempre que la version de bitsandbytes y CUDA sea compatible; no se documentan pruebas en RTX 4090, A100 ni H100.
- Opciones de despliegue: transformers con `custom_code` (es la via documentada), text-generation-inference y endpoints compatibles segun las etiquetas del repositorio. No se publican pesos GGUF, por lo que llama.cpp u Ollama requeririan conversion previa no documentada. Tampoco se documenta compatibilidad con vLLM.
- Latencia y throughput: no disponibles.
- Advertencia de formato: el prompt debe terminar en `Answer:` sin espacio final; con espacio final las salidas se malforman.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Ayush10101/phi3-regime-classifier` | No disponible de forma verificada (base Phi-3-mini) | 4.096 tokens | Clasificacion de regimen de mercado en 3 clases, 33,0 % en 300 filas retenidas | MIT | Hugging Face, 0 descargas y 1 like en el momento de la ficha |
| `microsoft/Phi-3-mini-4k-instruct` | Aproximadamente 3.800 millones (segun el modelo base) | 4.096 tokens | Generacion de texto e instrucciones generales en ingles | MIT | Hugging Face, modelo oficial ampliamente distribuido |
| Arboles con boosting de gradiente (referencia interna del autor) | No aplica | No aplica | Misma tarea de clasificacion | No especificada | Implementacion local del autor; 33,9 % con particion solo futura |

No se dispone de datos para comparar con otros clasificadores de regimen de mercado publicados en la informacion proporcionada.

## Limitaciones y advertencias

- La model card incluye un aviso explicito: no usar para trading, inversion ni produccion. El rendimiento en datos retenidos es de 33,0 %, equivalente al azar en tres clases balanceadas.
- Riesgo alto de alucinacion y de falsa confianza: el modelo emite etiquetas con formato correcto aunque su capacidad predictiva sea nula, lo que puede inducir a error si se interpreta la salida como senal.
- Sesgo de prediccion grave: en 300 filas retenidas predijo 4 casos `sideways` frente a 102 reales, es decir, un colapso casi total de la clase mayoritaria real.
- Limitaciones de datos: las caracteristicas de entrada muestran muy poca capacidad predictiva del retorno a 20 dias; el sentimiento a 24 h es siempre 0,0 en entrenamiento, por lo que la caracteristica es inutil.
- Fuga de datos en la evaluacion original: la particion aleatoria con ventanas solapadas infla los resultados, como demuestra la diferencia entre 46,6 % y 33,9 % en el modelo de arboles.
- Limitacion de idioma: el ajuste solo se ha realizado y etiquetado en ingles.
- Limitacion de contexto y de tarea: el modelo no es un asistente financiero general; solo se entreno para devolver una palabra entre tres posibles.
- Restricciones de licencia: la licencia MIT permite uso comercial, pero el autor prohibe explicitamente el uso para operar o invertir, y el estado experimental desaconseja cualquier despliegue en produccion.
- Dependencia de hardware: los pesos en 4 bits bitsandbytes requieren GPU CUDA y una version concreta de librerias (transformers 4.45.2, peft 0.13.2 en el entrenamiento).
- Fragilidad de prompt: un espacio final tras `Answer:` provoca salidas malformadas, lo que complica la integracion automatica.
- Cobertura parcial de LoRA: solo se ajustaron `o_proj` y `down_proj`, y el autor reconoce que esto puede limitar la adaptacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Ayush10101/phi3-regime-classifier
- Modelo base: https://huggingface.co/microsoft/Phi-3-mini-4k-instruct
- Proyecto MarketPulse: mencionado en la model card sin enlace disponible en la informacion proporcionada
- Datos de precios: Yahoo Finance mediante la libreria yfinance (sin enlace especifico en la model card)
