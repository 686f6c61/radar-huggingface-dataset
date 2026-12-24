# frelandis/DVAE26-Project-ImageData

## Resumen
DVAE26-Project-ImageData es una red neuronal convolucional (CNN) pequena de aproximadamente 106.000 parametros, entrenada para clasificar digitos manuscritos del conjunto MNIST. Lo desarrolla el usuario frelandis como parte de un proyecto de curso de AI Engineering y se publica en Hugging Face bajo la etiqueta `image-classification` con licencia MIT.

El modelo resuelve una tarea de clasificacion de imagenes muy acotada (10 clases, imagenes de 28x28 pixeles monocromo) y reporta una precision de validacion del 99,43 % y de test del 99,24 %. Su relevancia es practica y docente: sirve como referencia minima de despliegue con PyTorch, como ejemplo de pipeline completo de entrenamiento y como base para demos interactivas de dibujo de digitos.

No se trata de un modelo generativo ni de lenguaje: no tiene contexto, no soporta instrucciones y no esta pensado para produccion a escala, sino como pieza didactica reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (red neuronal convolucional) |
| Parametros totales | ~106.000 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (no es modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (modelo de vision, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | pesos PyTorch (libreria `pytorch`); no se especifica safetensors ni GGUF |

## Arquitectura y entrenamiento
Se trata de una CNN pequena de aproximadamente 106.000 parametros. La model card no detalla el numero de capas, los canales, el tamano de kernel, ni las funciones de activacion o regularizacion empleadas. Tampoco se documenta si se uso normalizacion por lotes, dropout u otras tecnicas.

El entrenamiento se realizo sobre el conjunto MNIST (digitos manuscritos, 10 clases), segun indica la propia model card en el contexto de un curso de AI Engineering. No se publican detalles sobre el numero de epocas, el optimizador, la tasa de aprendizaje, el pipeline de augmentacion ni si hubo validacion cruzada. Los resultados reportados son 99,43 % en validacion y 99,24 % en test. No hay constancia de RLHF, DPO ni tecnicas de alineacion, algo esperable dado que es un clasificador discriminativo, no un modelo generativo.

## Capacidades
- Clasificacion de imagenes de digitos manuscritos (10 clases, 0-9) a partir de entradas de 28x28 pixeles monocromo.
- Inferencia en PyTorch mediante `model` de la libreria `pytorch`.
- Devolucion de probabilidades por clase (la demo muestra "predicted probabilities" ademas de lo que "ve" el modelo).
- Integracion con una app Gradio local (`app.py`) que permite dibujar un digito y ver la prediccion.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision general.
- No soporta tool calling, function calling ni uso como agente.
- No es multilingue ni tiene capacidades linguisticas.
- No tiene modo de pensamiento (thinking mode) ni etiquetas think.

## Casos de uso
- Demo educativa de vision por computador: permite mostrar en un aula o taller como se entrena y despliega una CNN sobre MNIST, con una interfaz Gradio local para dibujar digitos y ver las probabilidades por clase.
- Lectura de formularios con digitos manuscritos acotados: en escenarios controlados con entradas segmentadas en 28x28 (por ejemplo, casillas de codigos postales o numeros de cuenta), el modelo puede clasificar cada caracter individualmente.
- Componente de preprocesado en pipelines OCR: puede actuar como clasificador de digitos aislados para verificar o corregir la salida de un OCR en campos numericos especificos.
- Prototipado rapido de clasificadores de imagenes: su tamano (~106.000 parametros) y su licencia MIT lo hacen adecuado como plantilla para adaptar la CNN a nuevos datasets de imagenes pequenas.
- Validacion de infraestructura de despliegue: sirve para probar el flujo de empaquetado y servicio (Docker, endpoints locales, Gradio) con un modelo de muy bajo coste computacional antes de pasar a modelos mayores.
- Aplicacion de autoaprendizaje de digitos en dispositivos de bajo recurso: dado su reducido numero de parametros, es viable ejecutarlo en CPUs, Raspberry Pi u otros entornos embebidos sin GPU.

## Benchmarks y rendimiento
Se han publicado los siguientes resultados en la model card (no se ofrece tabla comparativa con otros modelos):

| Metrica | Valor |
|---|---|
| Precision en validacion | 99,43 % |
| Precision en test | 99,24 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: inferior a 1 MB, al ser un modelo de ~106.000 parametros en precision estandar (estimacion orientativa, no documentada por el autor).
- GPU recomendadas: no se documentan; el modelo puede ejecutarse en CPU sin necesidad de GPU dedicada.
- Si cabe en consumer GPU: si, en cualquier GPU consumer actual (RTX 3080/4090, etc.) y en tarjetas de gama baja (GTX 1650 o anteriores), asi como en CPU.
- Opciones de despliegue: PyTorch en local, mediante la app Gradio incluida en el repositorio (`pip install -r requirements.txt && python app.py`); no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas para modelos de lenguaje, no aplicables a esta CNN).
- Latencia y throughput estimados: no disponibles; la model card no proporciona mediciones. Por el tamano del modelo, la inferencia deberia ser del orden de milisegundos en CPU y sub-milisegundos en GPU (estimacion no confirmada por el autor).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| frelandis/DVAE26-Project-ImageData | CNN | ~106.000 | 28x28 monocromo, 10 clases | 99,43 % val / 99,24 % test | MIT | Hugging Face (0 descargas, 0 likes) |
| CNN tipica sobre MNIST (LeNet-5) | CNN | ~60.000 | 28x28 monocromo, 10 clases | ~99 % en MNIST | variable segun implementacion | Implementaciones multiples en repos academicos |
| MLP sobre MNIST | MLP | ~100.000-200.000 | 28x28 monocromo, 10 clases | ~98 % en MNIST | variable | Multiples implementaciones |

No se dispone de benchmarks comparativos oficiales del autor frente a estos modelos; los valores para las alternativas son orientativos y no proceden de la informacion proporcionada.

## Limitaciones y advertencias
- Es un modelo de clasificacion de imagenes de 28x28 monocromo limitado a los 10 digitos de MNIST; no generaliza a otras tareas de vision, a texto, a color ni a resoluciones superiores sin reentrenamiento.
- Riesgo de alucinacion en el sentido de predicciones confundentes: puede asignar alta probabilidad a una clase incorrecta cuando la entrada se aleja de la distribucion de MNIST (por ejemplo, digitos desenfocados, rotados o con ruido).
- Sesgos conocidos: no se documenta un analisis de sesgos; al estar entrenado sobre MNIST, refleja los sesgos de ese dataset (distribucion de estilos de escritura, texto blanco sobre fondo negro).
- Limitaciones de idioma: no tiene capacidades linguisticas; no aplica.
- Restricciones de licencia: licencia MIT, permite uso comercial, modificacion y redistribucion con la atribucion correspondiente y manteniendo el aviso de copyright.
- Caveat para produccion: la model card indica que la demo en Gradio no puede alojarse en el plan gratuito de Hugging Face porque requiere PyTorch, por lo que debe ejecutarse localmente; el repo pesa 0.0 GB, lo que confirma que los pesos ocupan un espacio minimo pero tambien que no se documenta un empaquetado optimizado.
- No se incluyen datos sobre preprocesado, normalizacion de entradas ni requisitos exactos del formato de tensor, por lo que el usuario debe consultar el repositorio de GitHub para integrarlo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/frelandis/DVAE26-Project-ImageData
- Repositorio de GitHub del proyecto: https://github.com/frelandis/DVAE26-project
- Dataset MNIST (referenciado en la model card): no se proporciona enlace directo en la informacion disponible.
