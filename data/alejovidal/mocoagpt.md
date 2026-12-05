# alejovidal/MocoaGPT

## Resumen

MocoaGPT es un modelo de lenguaje de tipo GPT decoder-only con 20.426.496 parámetros, entrenado desde cero con PyTorch por el autor alejovidal como trabajo final de un curso de Inteligencia Artificial. Su proposito es doble: por un lado, servir como ejercicio pedagogico de construccion completa de un LLM (tokenizador, arquitectura, pre-entrenamiento y ajuste fino); por otro, actuar como asistente especializado en Mocoa, capital del departamento del Putumayo (Colombia), y en contenidos generales de esa region amazonica.

El modelo parte de un pre-entrenamiento sobre unos 50 millones de tokens de Wikipedia en espanol (202 MB) mas un corpus propio sobre Mocoa y el Putumayo, y despues recibe un ajuste fino supervisado (SFT) con 212 pares pregunta-respuesta. La arquitectura es un transformer decoder-only estilo GPT-2 con pre-LayerNorm, 8 capas, 6 cabezas de atencion, dimension de modelo 384, MLP de 384 a 1536 con activacion GELU y pesos de embedding compartidos con la proyeccion de salida. El vocabulario es un BPE a nivel de bytes de 16.000 tokens entrenado desde cero.

Su relevancia es fundamentalmente educativa y de nicho: demuestra que es posible entrenar un modelo funcional en castellano en 45 minutos sobre una GPU de portatil (RTX 5050 Laptop) y publicarlo con licencia MIT. No compite en capacidad general con modelos de miles de millones de parametros, pero ofrece un caso reproducible de extremo a extremo y un asistente muy acotado sobre una region concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT-2, pre-LayerNorm, embeddings compartidos con la salida |
| Parametros totales | 20.426.496 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | espanol |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria pytorch, PyTorchModelHubMixin) |

Detalles adicionales de arquitectura: 8 capas, 6 cabezas de atencion, d_modelo 384, MLP 384 a 1536 a 384 con GELU, vocabulario de 16.000 tokens BPE a nivel de bytes. Tokens especiales: bos, eos, pad, unk, etiquetas de usuario y de asistente. Tamano del repositorio: 0,2 GB.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso con pre-LayerNorm y pesos de embedding compartidos entre la entrada y la capa de salida, siguiendo el esquema clasico de GPT-2 a escala reducida. El tokenizador BPE a nivel de bytes se entreno desde cero con un vocabulario de 16.000 tokens, lo que evita dependencias de tokenizadores de terceros y mantiene el modelo autocontenido. La ventana de contexto es de 256 tokens, coherente con el regimen de entrenamiento.

El pre-entrenamiento consistio en prediccion del siguiente token sobre aproximadamente 50 millones de tokens (Wikipedia en espanol, 202 MB, mas un corpus Mocoa-Putumayo), durante 8.000 pasos con lote efectivo de 64 por 256 tokens, optimizador AdamW (beta 0,9 y 0,95, weight decay 0,1), learning rate 8e-4 con calentamiento y decaimiento coseno, y precision bfloat16. El entrenamiento completo se ejecuto en 45 minutos sobre una RTX 5050 Laptop GPU, alcanzando una perdida de validacion final de 3,39 (perplejidad aproximada de 30). Posteriormente se aplico un ajuste fino supervisado con 212 pares pregunta-respuesta sobre Mocoa y el Putumayo durante 8 epocas, calculando la perdida unicamente sobre los tokens de la respuesta. El repositorio incluye una carpeta `base_preentrenado/` con el modelo previo al SFT, util para experimentos de continuacion de texto. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generacion de texto en espanol y continuacion de texto a partir de un prefijo (modelo base en `base_preentrenado/`).
- Respuesta a preguntas sobre Mocoa y el departamento del Putumayo, gracias al ajuste fino supervisado.
- Formato conversacional de un solo turno mediante los tokens especiales de usuario y de asistente.
- Capacidad de rechazo controlado: en los ejemplos de la model card, el modelo indica cuando no dispone de datos verificados (por ejemplo, horarios y precios de atracciones turisticas).
- No dispone de tool calling ni function calling.
- No dispone de modo de razonamiento explicito ni etiquetas think.
- No dispone de capacidades de vision, audio ni multimodalidad.
- Capacidades multilingues limitadas al espanol; no se documenta soporte de otros idiomas.
- No se documenta soporte de agentes ni de razonamiento multi-paso.

## Casos de uso

- Asistente turistico local de Mocoa y el Putumayo: responde preguntas sobre atractivos como la Reserva Fin del Mundo, el Canon del Mandiyaco, Hornoyaco u Ojo de Dios, usando los 256 tokens de contexto para mantener una pregunta y su respuesta. Adecuado por su ajuste especifico, siempre con verificacion humana de datos sensibles como horarios o precios.
- Material didactico para ensenar LLM desde cero: el repositorio incluye codigo, curva de entrenamiento y pesos base, lo que permite reproducir el pipeline completo (tokenizador, pre-entrenamiento y SFT) en una GPU de consumo en menos de una hora.
- Experimentos de continuacion de texto en espanol a baja escala: la carpeta `base_preentrenado/` sirve para probar tecnicas de decodificacion (temperatura, top-k, top-p) sobre un modelo de 20 millones de parametros con perplejidad de validacion de 30.
- Punto de partida para ajuste fino especifico de dominio: con 212 pares de ejemplo ya se observa especializacion, de modo que el modelo es un banco de pruebas barato para estudiar como el SFT sobreescribe conocimiento en modelos pequenos.
- Demostracion educativa de sesgos y alucinacion: util en docencia para ilustrar los limites de un modelo diminuto entrenado con 50 millones de tokens y comparar su comportamiento con modelos de mayor escala.
- Prototipado de chatbots de nicho en entornos con recursos muy limitados: al ocupar 0,2 GB en safetensors y requerir muy poca VRAM, puede ejecutarse en CPU o en GPUs de gama baja para pruebas de integracion antes de migrar a un modelo mayor.
- Generacion de textos breves de divulgacion sobre la Amazonia colombiana: redaccion de parrafos descriptivos sobre la region, siempre con revision editorial posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo de rendimiento documentado es la perdida de validacion del pre-entrenamiento (3,39) y la perplejidad resultante (aproximadamente 30).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (20,4 millones de parametros en bfloat16 o float32 ocupan decenas de MB; el repositorio completo pesa 0,2 GB).
- GPU recomendadas: cualquier GPU moderna sirve; el modelo se entreno en una RTX 5050 Laptop GPU, por lo que tarjetas de gama de entrada como RTX 3050, RTX 4060 o superiores son mas que suficientes. Tambien funciona en CPU.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU.
- Opciones de despliegue: al usar PyTorchModelHubMixin y un script `modelo.py` propio, la inferencia se realiza cargando el modulo con `from_pretrained` y el tokenizador con la libreria `tokenizers`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, y no se publican pesos en GGUF.
- Latencia y throughput: no disponibles de forma medida; por el tamano del modelo, la generacion de 100 tokens deberia ser del orden de decimas de segundo en GPU moderna, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| MocoaGPT | 20,4 M | 256 | es | MIT | GPT-2 reducido, pre-entrenado y ajustado desde cero sobre Wikipedia es + corpus Mocoa-Putumayo |
| GPT-2 small | 124 M | 1.024 | en (principalmente) | MIT | Modelo de referencia de OpenAI, mucho mayor y con mas contexto, pero no especializado en espanol ni en la region |
| Modelos GPT minimos de caracteres (por ejemplo, nanoGPT) | 10 a 50 M | variable (tipicamente 256 a 1.024) | en | MIT | Implementaciones pedagogicas de referencia; MocoaGPT anade tokenizador BPE en espanol y un SFT de dominio |

No se dispone de comparaciones con benchmarks comunes (MMLU, HumanEval, GSM8K) para ninguno de estos modelos en la informacion proporcionada, por lo que la comparativa es estructural y no de rendimiento medido.

## Limitaciones y advertencias

- Modelo diminuto y educativo: puede equivocarse o inventar datos; la propia model card advierte de que no debe usarse como fuente de informacion sin verificacion.
- Ventana de contexto de solo 256 tokens, lo que impide conversaciones largas o documentos extensos.
- Entrenado con unos 50 millones de tokens, muy por debajo de los regimenes habituales, lo que limita el conocimiento general y favorece la alucinacion fuera del dominio de Mocoa y el Putumayo.
- Responde mejor a preguntas parecidas a las de su dataset de ajuste fino (212 pares); la generalizacion fuera de ese conjunto es limitada.
- Sesgos conocidos: no se documentan evaluaciones de sesgo; al derivar de Wikipedia en espanol y de un corpus pedagogico local, puede heredar sesgos de esas fuentes.
- Soporte unicamente de espanol; no se garantiza un comportamiento correcto en otros idiomas.
- Licencia MIT para codigo y pesos, lo que permite uso comercial, pero los datos de Wikipedia estan bajo CC BY-SA 4.0 y el corpus Mocoa-Putumayo es una sintesis pedagogica de fuentes oficiales, por lo que conviene revisar las obligaciones de atribucion si se redistribuye contenido derivado.
- No hay soporte documentado de tool calling, agentes ni modos de razonamiento, lo que descarta su uso en pipelines que requieran esas capacidades.
- El autor no ha publicado benchmarks estandar, por lo que no es posible comparar su calidad de forma objetiva con otros modelos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alejovidal/MocoaGPT
- Codigo fuente: https://github.com/aLEAsu/LLM-DESDE-CERO
- Video explicativo: enlace pendiente segun la model card
- Dataset de pre-entrenamiento: https://huggingface.co/datasets/wikimedia/wikipedia (version 20231101.es)
