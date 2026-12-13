# najem23/Zer0Day-1.7B-LoRA

## Resumen

Zer0Day-1.7B-LoRA es un adaptador LoRA para el modelo base Qwen/Qwen3-1.7B, desarrollado por el usuario najem23 y publicado en Hugging Face. Se trata de un ajuste fino (fine-tune) orientado a ciberseguridad, entrenado sobre aproximadamente un millón de documentos publicos de seguridad (unos 240 millones de tokens) y pensado como asistente para explicar clases de vulnerabilidades, leer fragmentos de codigo y practicar en entornos legales como OWASP Juice Shop.

El modelo no es un modelo desde cero: el adaptador solo funciona junto al modelo base Qwen3-1.7B, que aporta la arquitectura transformer densa de 1,7 mil millones de parametros. El interes principal del proyecto es metodologico: demuestra que es posible realizar un ajuste fino especializado con recursos gratuitos (2x T4 en Kaggle, coste de 0 dolares, unas 19,6 horas de entrenamiento) usando Unsloth, Transformers y PEFT.

Es relevante ahora como ejemplo de adaptacion barata de un modelo pequeno a un dominio tecnico concreto, aunque sus resultados son modestos (58,3 % en una prueba de triaje de 446 informes frente al 52,5 % del modelo base) y el autor los describe explicitamente como pruebas informales, no benchmarks. El repositorio ocupa 0,1 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Qwen3-1.7B |
| Parametros totales | 1,7B en el modelo base; el adaptador LoRA es de rango 16 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-1.7B; no se especifica en la model card) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA con r=16, alpha=32 y dropout 0 sobre todas las proyecciones de atencion y MLP del modelo base Qwen3-1.7B. El entrenamiento se realizo con Unsloth, Transformers y PEFT, usando AdamW de 8 bits, learning rate 2e-4 y scheduler coseno. Los datos consisten en aproximadamente 1,01 millones de documentos publicos de ciberseguridad (unos 240 millones de tokens), empaquetados en bloques de 2.048 tokens; las fuentes individuales no se listan. El entrenamiento se ejecuto en 2x T4 del tier gratuito de Kaggle durante unas 19,6 horas (dos sesiones), con un coste de 0 dolares, y la perdida descendio de 2,72 a 2,26.

Al final se anadio un ajuste fino corto de identidad (unas 160 ejemplos) para que el modelo se presente como Zer0Day. No se documenta uso de RLHF ni DPO; el entrenamiento es de ajuste supervisado sobre texto del dominio. La innovacion destacable es de proceso, no de arquitectura: demuestra un flujo reproducible de especializacion de un modelo pequeno con GPU gratuita y herramientas open source.

## Capacidades

- Generacion de texto en ingles con enfoque en ciberseguridad.
- Explicacion de clases de vulnerabilidades: XSS, IDOR, inyeccion SQL, entre otras.
- Lectura y comentario de fragmentos de codigo pequenos.
- Triaje de informes de vulnerabilidad (valido frente a invalido) con precision modesta.
- Identidad propia: se presenta como Zer0Day gracias al ajuste fino de identidad.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: limitadas al ingles.
- Capacidades especiales (vision, audio, modo thinking): no documentadas.

## Casos de uso

- Formacion en seguridad: el modelo explica clases de vulnerabilidad (XSS, IDOR, SQL injection) a desarrolladores junior; su ajuste sobre documentos de seguridad le da vocabulario del dominio, aunque conviene verificar cada respuesta.
- Practica en laboratorios legales: uso como guia interactiva en entornos como OWASP Juice Shop, donde el coste de un error es bajo y el modelo puede sugerir vectores de prueba.
- Triaje preliminar de informes: clasificar informes de vulnerabilidad como validos o invalidos antes de la revision humana; su 58,3 % en la prueba del autor lo hace adecuado solo como primer filtro, nunca como decision final.
- Asistente de lectura de codigo: comentar fragmentos pequenos y senalar posibles patrones inseguros en revisiones informales, integrado en un editor o chat interno.
- Experimentacion con fine-tuning barato: servir de plantilla reproducible para equipos que quieran especializar Qwen3-1.7B con LoRA en Kaggle o hardware consumer.
- Generacion de material didactico: redactar explicaciones y ejercicios sobre conceptos de seguridad para cursos internos, con revision posterior por un experto.
- Chatbot de concienciacion: responder preguntas basicas de seguridad a empleados en ingles, con un aviso claro de que no sustituye a una revision profesional.

## Benchmarks y rendimiento

| Prueba | Baseline (Qwen3-1.7B) | Zer0Day-1.7B-LoRA |
|---|---|---|
| Triaje valido/invalido, 446 informes retenidos (50/50) | 52,5 % | 58,3 % |
| Juego "real o falso" de 6 cartas | 4/6 | 6/6 |

El azar en la prueba de triaje es del 50 %. El propio autor califica estas pruebas de pequenas e informales, no benchmarks. No se han publicado resultados de MMLU, HumanEval, GSM8K ni similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base de 1,7B en fp16 requiere aproximadamente 3,4 GB solo para pesos; con overhead de inferencia, entre 4 y 6 GB. El adaptador LoRA anade una cantidad marginal (repo de 0,1 GB).
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM; el entrenamiento se hizo con 2x T4 (16 GB cada una).
- Cabe en GPU consumer: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 y similares; en GPUs de 8 GB con cuantizacion del modelo base.
- Opciones de despliegue: Transformers + PEFT (flujo documentado por el autor); vLLM, llama.cpp, Ollama y TGI son viables con el modelo base, pero no se documenta la conversion del adaptador a GGUF ni su integracion en esos motores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zer0Day-1.7B-LoRA | 1,7B (base) + LoRA r=16 | no disponible | Ciberseguridad (adaptador) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3-1.7B | 1,7B | no disponible en la informacion | Proposito general | Apache 2.0 | Hugging Face |
| Adaptadores de seguridad sobre modelos pequenos (genericos) | variable | variable | Ciberseguridad | variable | Hugging Face |

La comparacion directa con alternativas especializadas en ciberseguridad no esta disponible en la informacion proporcionada. Frente a su modelo base, Zer0Day mejora el triaje en 5,8 puntos porcentuales, pero el autor senala que en ocasiones explica peor que el base (por ejemplo, en un fragmento de inyeccion SQL).

## Limitaciones y advertencias

- Modelo pequeno (1,7B): puede equivocarse, ser vago e inventar hechos como numeros, fechas y nombres.
- Precision de triaje modesta (58,3 %), apenas por encima del azar; no apto para decisiones automatizadas.
- En algunos casos explica peor que el modelo base sin ajustar.
- Solo ingles; puede repetir patrones de su texto de entrenamiento.
- Puede describir tecnicas de ataque: usarlo solo en sistemas propios o con autorizacion explicita.
- Fuera de alcance segun el autor: atacar sistemas sin permiso, decisiones donde un error cause dano y sustituir una revision de seguridad real.
- Las fuentes del dataset de entrenamiento no se listan, lo que dificulta auditar sesgos y procedencia.
- Licencia Apache 2.0 permite uso comercial, pero el adaptador depende del modelo base Qwen3-1.7B y de sus propios terminos.
- Sin descargas ni likes en el momento de la consulta: ecosistema de validacion practicamente nulo.

## Enlaces

- Hugging Face: https://huggingface.co/najem23/Zer0Day-1.7B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Unsloth: https://github.com/unslothai/unsloth
- PEFT: https://github.com/huggingface/peft
- Transformers: https://github.com/huggingface/transformers
- OWASP Juice Shop: https://owasp.org/www-project-juice-shop/
