# MASF84/Qwen-Children-Educational-Assistant

## Resumen

Qwen-Children-Educational-Assistant es un adaptador LoRA (PEFT) publicado por el usuario MASF84 sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct. Por su nombre, el adaptador esta orientado a un uso educativo infantil, aunque la model card no documenta ni el proceso de entrenamiento ni los datos empleados para el ajuste fino. El repositorio tiene un tamano de 0.0 GB, lo que es coherente con un adaptador LoRA de dimension reducida sobre un modelo de 0.5 mil millones de parametros.

El modelo base, Qwen2.5-0.5B-Instruct, es un transformer decoder-only de la familia Qwen2.5 de Alibaba, con 0.49 mil millones de parametros, contexto nativo de 32 768 tokens y capacidad multilingue. El adaptador hereda la arquitectura y el tokenizador del base, y anade pesos LoRA entrenados por el autor.

La relevancia de esta ficha es limitada: se trata de un artefacto con cero descargas y cero likes, sin licencia declarada, sin idiomas declarados y con una model card que es practicamente la plantilla por defecto de Hugging Face sin rellenar. Debe tratarse como un experimento personal no validado, no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | 0.49 mil millones (modelo base Qwen2.5-0.5B-Instruct); parametros del adaptador no disponibles |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32 768 tokens (heredada del modelo base Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | no disponible en el repositorio del adaptador; el base admite cuantizacion a 8 y 4 bits (GPTQ, AWQ, GGUF) mediante herramientas externas |
| Idiomas soportados | no disponible (el modelo base Qwen2.5 soporta chino, ingles y otros idiomas, pero el adaptador no declara idiomas) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only con atencion causal estandar, RoPE y normalizacion RMSNorm, tal como corresponde a la familia Qwen2.5. El adaptador se distribuye en formato PEFT 0.22.0 y se carga sobre el modelo base sin modificar sus pesos originales. No se dispone de informacion sobre el rango del LoRA, el alpha, las capas objetivo ni el numero de parametros entrenados.

La model card no documenta el dataset de entrenamiento, el numero de tokens, la composicion de los datos, ni si se aplicaron tecnicas de RLHF, DPO o SFT. Tampoco se especifican hiperparametros, hardware utilizado ni duracion del entrenamiento. Cualquier afirmacion sobre el proceso de ajuste fino seria especulativa.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Qwen2.5-0.5B-Instruct.
- Razonamiento basico y respuesta a preguntas simples, limitado por el tamano del modelo base (0.5B).
- Generacion de codigo a pequena escala, con fiabilidad baja en tareas complejas.
- Capacidad multilingue heredada del base (chino e ingles principalmente), aunque el adaptador no declara idiomas.
- Soporte de tool calling y function calling heredado del base, sujeto a la fidelidad del adaptador.
- Modo conversacional multi-turno dentro de la ventana de 32 768 tokens del base.
- Orientacion educativa infantil: el nombre del adaptador sugiere un ajuste para explicaciones sencillas, pero no hay evidencia documentada de ello.

## Casos de uso

- Prototipado de asistentes educativos para ninos: el adaptador puede probarse como capa de ajuste sobre Qwen2.5-0.5B-Instruct para generar explicaciones simplificadas, aunque sin validacion pedagogica documentada.
- Experimentacion academica con LoRA: sirve como ejemplo de adaptador PEFT de bajo coste para estudiar el efecto del ajuste fino en un modelo de 0.5B.
- Generacion de cuentos y actividades escolares: el modelo base puede producir textos cortos y el adaptador podria modular el tono, siempre con revision humana.
- Chatbot de apoyo a deberes en entornos controlados: util para pruebas de concepto en las que se requiera un modelo pequeno que quepa en CPU o GPU de gama baja.
- Fine-tuning incremental: al ser un adaptador LoRA, puede combinarse o reentrenarse sobre el mismo base para dominios especificos.
- Despliegue en dispositivos con recursos limitados: el base de 0.5B en cuantizacion de 4 bits ocupa del orden de 0.3-0.5 GB, lo que permite ejecucion en portatiles y moviles de gama alta mediante llama.cpp u Ollama.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye evaluaciones, y el autor no reporta metricas en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia del base en FP16: aproximadamente 1 GB; en cuantizacion de 8 bits, unos 0.5-0.6 GB; en 4 bits, unos 0.3-0.4 GB. El adaptador LoRA anade una cantidad marginal de memoria.
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090). Tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente todas las GPU dedicadas modernas e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers con PEFT, llama.cpp (requiere fusionar el adaptador y convertir a GGUF), Ollama (tras conversion), vLLM (con soporte LoRA), TGI (con adaptadores PEFT).
- Latencia y throughput: no disponibles. En una RTX 4090 se espera un throughput alto (cientos de tokens por segundo) por el reducido tamano del base, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MASF84/Qwen-Children-Educational-Assistant | 0.49B (base) + LoRA | 32 768 (base) | no disponible | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-0.5B-Instruct | 0.49B | 32 768 | Apache 2.0 (segun el base) | Hugging Face, ampliamente usado |
| Qwen/Qwen2.5-1.5B-Instruct | 1.5B | 32 768 | Apache 2.0 (segun el base) | Hugging Face, ampliamente usado |
| meta-llama/Llama-3.2-1B-Instruct | 1.2B | 131 072 | Llama 3.2 Community License | Hugging Face, ampliamente usado |

La comparativa se limita a parametros, contexto y licencia, ya que no hay benchmarks publicados para el adaptador. El adaptador no aporta ventajas medibles frente al base sin evaluacion.

## Limitaciones y advertencias

- Model card practicamente vacia: no documenta datos, entrenamiento, evaluacion ni uso previsto.
- Licencia no declarada: no se puede garantizar el uso comercial ni la redistribucion.
- Idiomas no declarados: el comportamiento multilingue del adaptador es incierto.
- Riesgo elevado de alucinacion y respuestas incorrectas, agravado por el tamano reducido del base (0.5B).
- Sin validacion pedagogica: el uso educativo infantil requiere revision por adultos y filtros de seguridad adicionales.
- Cero descargas y cero likes: no hay evidencia de uso ni de calidad por parte de la comunidad.
- El adaptador puede degradar capacidades del base si el ajuste fue agresivo o con datos de baja calidad; no hay forma de saberlo sin evaluacion.
- Sesgos heredados del modelo base Qwen2.5, no documentados en el adaptador.
- No apto para produccion sin una evaluacion exhaustiva previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MASF84/Qwen-Children-Educational-Assistant
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Paper de referencia citado en los tags (Lacoste et al., 2019, sobre impacto ambiental): https://arxiv.org/abs/1910.09700
- Libreria PEFT: https://github.com/huggingface/peft
- Calculadora de impacto ambiental ML: https://mlco2.github.io/impact
