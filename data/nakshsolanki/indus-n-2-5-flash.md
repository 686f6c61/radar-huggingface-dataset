# Nakshsolanki/indus-n-2.5-flash

## Resumen

Indus N 2.5 Flash es un ajuste fino mediante PEFT (adaptadores LoRA) publicado por Nakshsolanki sobre el modelo base NVIDIA Nemotron 3.5 Lightning 30B-A3B en BF16. Se presenta como una variante orientada a velocidad, desarrollo de software y seguridad dentro de la línea Indus Gen 2, con soporte declarado para inglés e hindi. El repositorio se publicó el 23 de noviembre de 2026 y, en el momento de la consulta, registra cero descargas y cero likes.

El modelo hereda la arquitectura del base Nemotron 3.5 Lightning, un diseño Mixture-of-Experts con 30.000 millones de parámetros totales y aproximadamente 3.000 millones de parámetros activos por token (según la nomenclatura 30B-A3B). Al tratarse de un adaptador PEFT, no distribuye pesos completos propios: requiere cargar el modelo base y aplicar los adaptadores, lo que condiciona su despliegue y su huella de memoria.

Su relevancia es limitada pero concreta: ofrece un ajuste ligero y con licencia Apache 2.0 para tareas de generación de código y asistencia al desarrollador en un modelo MoE de gran tamaño, aunque la documentación disponible no aporta detalles sobre el dataset de ajuste, la metodología de entrenamiento ni evaluaciones cuantitativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (heredada de NVIDIA Nemotron 3.5 Lightning) |
| Parametros totales | 30B (modelo base) |
| Parametros activos | ~3B (nomenclatura A3B del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repositorio contiene adaptadores PEFT; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles, hindi |
| Licencia | Apache 2.0 |
| Formato de pesos | Adaptadores PEFT (libreria `peft`); el modelo base se distribuye en BF16 |

## Arquitectura y entrenamiento

El modelo base NVIDIA Nemotron 3.5 Lightning 30B-A3B es un transformer con arquitectura Mixture-of-Experts de 30.000 millones de parámetros totales y unos 3.000 millones activos por token, lo que reduce el coste de inferencia frente a un modelo denso equivalente. Indus N 2.5 Flash no modifica esa arquitectura: se distribuye como adaptador PEFT entrenado sobre el base en precisión BF16.

La model card no documenta el número de tokens de entrenamiento, la composición del dataset de ajuste, ni si se emplearon técnicas de RLHF, DPO u otras. Los únicos indicios sobre el objetivo del ajuste son las etiquetas del repositorio (`coding`, `security`, `vibe code`, `flash`) y la descripción del autor, que menciona especialización en código de producción, interfaces de aplicación y buenas prácticas de seguridad. No se dispone de información sobre innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en inglés e hindi.
- Generación y asistencia de código, con énfasis declarado en código de producción, interfaces de aplicación y alertas personalizadas.
- Formateo de salida en Markdown.
- Orientación a buenas prácticas de seguridad y privacidad, según la model card.
- No se documenta soporte de tool calling o function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento extendido (etiquetas think), visión, audio ni otras modalidades.
- Capacidades multilingües limitadas a los dos idiomas declarados en las etiquetas.

## Casos de uso

- Asistencia a desarrolladores en el editor: el modelo puede generar fragmentos de código y explicaciones en Markdown, aprovechando su ajuste orientado a código y su licencia Apache 2.0 para integrarse en herramientas internas sin restricciones comerciales.
- Generación de interfaces de aplicación: la model card destaca la creación de interfaces limpias y alertas personalizadas, por lo que encaja en flujos de prototipado rápido de componentes de interfaz.
- Revisión de código con foco en seguridad: las etiquetas `security` y la descripción del autor sugieren su uso para señalar prácticas inseguras en revisiones automatizadas, aunque no hay evaluaciones publicadas que lo respalden.
- Chat de desarrollo en inglés e hindi: el soporte declarado de ambos idiomas permite atender consultas técnicas en equipos con desarrolladores hispanohablantes de la India o usuarios de hindi.
- Documentación técnica automatizada: generación de comentarios, README y descripciones de funciones en Markdown a partir de código fuente.
- Prototipado de asistentes conversacionales: al ser un adaptador PEFT sobre un MoE de 30B, puede desplegarse como backend de chat en entornos con GPU de gama alta, siempre que se cargue primero el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: al ser un adaptador PEFT, el requisito dominante es el del modelo base Nemotron 3.5 Lightning 30B-A3B en BF16, que ronda los 60 GB de VRAM solo para pesos; con cuantizacion a 8 bits se situaria en torno a 30 GB y a 4 bits en torno a 15-18 GB, aunque no se han publicado medidas oficiales para este ajuste.
- GPU recomendadas: para BF16, GPU de 80 GB como A100 o H100; para cuantizacion en 4 bits, GPU de 24 GB como RTX 4090 o L40S.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) si se cuantiza el modelo base a 4 bits; no en BF16.
- Opciones de despliegue: vLLM o TGI para el modelo base con adaptadores LoRA; llama.cpp u Ollama únicamente si el modelo base se convierte a GGUF y el adaptador se fusiona previamente. La libreria declarada es `peft`, por lo que la carga directa requiere transformers con soporte PEFT.
- Latencia y throughput: no disponibles. La arquitectura MoE con ~3B activos sugiere un throughput superior al de un modelo denso de 30B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Indus N 2.5 Flash | 30B totales / ~3B activos (base) | No disponible | Apache 2.0 | Hugging Face (adaptador PEFT) | Ajuste ligero sobre Nemotron 3.5 Lightning |
| NVIDIA Nemotron 3.5 Lightning 30B-A3B | 30B totales / ~3B activos | No disponible | No disponible en la informacion | Hugging Face (modelo base) | Modelo base sin el ajuste de Indus |
| Alternativas MoE de ~30B | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificados para comparar |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un ajuste sobre un modelo base, hereda los sesgos de este, que no se detallan.
- Riesgo de alucinación: no evaluado; no hay benchmarks ni estudios de fiabilidad publicados.
- Limitaciones de idioma: solo inglés e hindi; no hay soporte declarado de castellano ni de otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el despliegue exige cargar el modelo base, cuyos términos deben verificarse por separado.
- Dependencia del modelo base: el repositorio solo contiene adaptadores PEFT; no es un modelo autónomo y no puede ejecutarse sin NVIDIA Nemotron 3.5 Lightning 30B-A3B.
- Madurez: cero descargas y cero likes en el momento de la consulta, sin evaluaciones independientes ni documentación de entrenamiento.
- Longitud de contexto desconocida: impide planificar casos de uso que requieran ventanas largas.
- Advertencia de producción: la ausencia de benchmarks y de detalles del dataset de ajuste desaconseja su uso en entornos críticos sin una evaluación propia previa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Nakshsolanki/indus-n-2.5-flash
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
