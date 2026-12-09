# houlahoula/houla-eddie-2b-GGUF

## Resumen

houla-eddie-2b es un ajuste fino mediante LoRA del modelo Qwen/Qwen3.5-2B, especializado en la banda británica de heavy metal Iron Maiden: datos sobre sus miembros, discografía, canciones, giras y la historia detrás de cada tema, además de la generación de letras originales en el estilo del grupo. Lo publica el usuario houlahoula como proyecto de fan no oficial, sin vinculación con la banda ni con su representación. El modelo resuelve el problema de tener un asistente temático pequeño y rápido que corra en local sin depender de un modelo grande en la nube.

La arquitectura es la del modelo base Qwen3.5-2B (transformer denso, 1.881.825.088 parámetros reales según safetensors), sobre el que se aplica un adaptador LoRA de rango 32 durante 3 épocas con tasa de aprendizaje 0.0002, que después se fusiona y se cuantiza a Q4_K_M en formato GGUF. El corpus de entrenamiento son 1520 respuestas generadas por un modelo profesor (mistral-small-latest) a partir de una ficha de hechos y una guía de estilo, sin usar letras reales de la banda.

Su rasgo técnico más destacable es el tratamiento de la cabeza MTP (Multi-Token Prediction) del modelo base, rebautizada como "prompter": al fusionar el adaptador LoRA en transformers esa capa se pierde, y la original predice peor tras el ajuste, por lo que se reentrena para decodificación especulativa. El modelo está pensado para inferencia local en inglés con contexto de 8192 tokens y licencia Apache 2.0.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3.5-2B) con cabeza MTP para decodificación especulativa |
| Parametros totales | 1.881.825.088 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8192 tokens (valor usado en los comandos de ejemplo de la model card) |
| Tipos de cuantizacion | Q4_K_M (modelo principal); Q8_0 (cabeza MTP suelta); Q4_K_M con capa MTP en Q8_0 (fichero combinado) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors para los parámetros originales del modelo base) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer denso de aproximadamente 1.880 millones de parámetros. Sobre él se aplica un ajuste fino con LoRA de rango 32, 3 épocas y tasa de aprendizaje 0.0002; el adaptador se fusiona después con los pesos base y se cuantiza a Q4_K_M para su distribución en GGUF. El razonamiento está desactivado: la plantilla de chat nunca abre un bloque de etiquetas think, de modo que el modelo responde directamente sin cadena de pensamiento explícita.

El corpus de entrenamiento consta de 1520 respuestas escritas por un modelo profesor (mistral-small-latest) a partir de una ficha de hechos y una guía de estilo, distribuidas por categoría: banda 80, miembros 200, álbumes 240, canciones 200, directos 120, composición de canciones 600 y "trampas" 80. No se emplearon letras reales: las canciones son textos originales que imitan la estructura, el narrador, los temas y las imágenes de la banda. La innovación técnica principal es el reentrenamiento de la cabeza MTP: con el modelo ajustado congelado, la cabeza aprende a predecir lo que este modelo concreto escribe (divergencia KL sobre las respuestas del corpus, tasa de aprendizaje baja). La aceptación medida sobre 60 ejemplos reservados (10597 tokens) pasa del 67% de la cabeza original al 73% de la reentrenada, aunque esa cifra offline no es directamente comparable con la aceptación de llama-server, que descarta el resto de un borrador al primer fallo.

## Capacidades

- Generación de texto conversacional en inglés sobre Iron Maiden: miembros, discografía, canciones, giras y contexto histórico de la banda.
- Composición de letras originales en el estilo de la banda (estructura, narrador, temáticas e imaginería), sin reproducir letras reales.
- Respuesta a preguntas factuales sobre cronología de álbumes, formación y autoría de canciones.
- Generación sin modo de razonamiento explícito: la plantilla de chat no abre bloques de etiquetas think.
- Decodificación especulativa opcional mediante la cabeza MTP reentrenada, que acelera la generación sin alterar el texto resultante.
- Compatibilidad con endpoints (tag endpoints_compatible) y con el ecosistema GGUF de llama.cpp, LM Studio, Ollama y llama.app.
- No dispone de tool calling, visión, audio ni capacidades de agente multi-paso documentadas en la información disponible.

## Casos de uso

- Asistente temático para fans: un chatbot local que responde preguntas sobre la discografía y la historia de la banda sin depender de servicios en la nube, adecuado por su tamaño reducido y su contexto de 8192 tokens para conversaciones multi-turno.
- Generación de letras originales: composición de textos nuevos en el estilo del grupo (estructura verso-estribillo, narrador épico, temáticas históricas y mitológicas) para proyectos creativos, sin riesgo de reproducir letras con derechos.
- Base para demos de decodificación especulativa: el repositorio incluye la cabeza MTP reentrenada y comandos de llama-server con --spec-type draft-mtp, lo que lo convierte en un ejemplo práctico para medir la aceleración en hardware propio.
- Aplicación educativa sobre ajuste fino: sirve como caso de estudio de LoRA de rango 32, fusión de adaptadores, cuantización GGUF y pérdida de la cabeza MTP al fusionar en transformers.
- Despliegue en dispositivos de gama baja: al ser un modelo de 2B cuantizado a Q4_K_M, puede ejecutarse en portátiles y equipos sin GPU dedicada para consultas ocasionales sobre la banda.
- Prototipado de asistentes de nicho: plantilla para crear asistentes especializados en un dominio concreto mediante destilación desde un modelo profesor y un corpus pequeño de respuestas guiadas.
- Pruebas de integración con llama.cpp: validación de los modos de carga con -md para la cabeza MTP suelta frente al fichero combinado con la cabeza integrada.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). Sí incluye medidas de velocidad y aceptación de la decodificación especulativa en llama-server con 12 prompts, decodificación greedy, máximo 400 tokens y --spec-draft-n-max 3:

| Variante | tok/s | Aceleración | Borradores | Aceptados | Aceptación | Mismo texto |
|---|---|---|---|---|---|---|
| baseline | 247,9 | ×1,00 | — | — | — | 12/12 |
| n-gram | 247,8 | ×1,00 | — | — | — | 12/12 |
| MTP original | 221,9 | ×0,90 | 264 | 119 | 45% | 12/12 |
| MTP reentrenado | 249,0 | ×1,00 | 234 | 129 | 55% | 12/12 |

La aceptación offline sobre 60 ejemplos reservados (10597 tokens) es del 67% para la cabeza original de Qwen y del 73% para la reentrenada. En la prueba real con llama-server la aceleración es prácticamente ×1,00, por lo que el autor advierte que la decodificación especulativa solo compensa si verificar varios tokens cuesta aproximadamente lo mismo que calcular uno, algo que depende del hardware y debe medirse en cada máquina.

## Requisitos de hardware

- VRAM estimada: el fichero principal en Q4_K_M ocupa una fracción de los 3,3 GB del repositorio completo; el modelo de 1,88 mil millones de parámetros en Q4_K_M ronda los 1,1-1,3 GB de pesos, más la caché KV para 8192 tokens.
- Cabe en GPU de consumo: tarjetas con 4 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060) pueden ejecutarlo íntegramente en GPU; también funciona en CPU.
- GPU de datacenter (A100, H100) no son necesarias para este tamaño; solo tendrían sentido para servir muchas peticiones concurrentes.
- Opciones de despliegue: llama.cpp (llama-server), LM Studio, Ollama y llama.app, según la model card.
- La cabeza MTP suelta en Q8_0 se carga con -md junto al modelo principal; el fichero combinado requiere --spec-type draft-mtp y puede ser rechazado por herramientas que no reconocen cabezas MTP.
- Throughput medido en la prueba del autor: 247,9 tok/s en baseline y 249,0 tok/s con la cabeza reentrenada en el hardware empleado (no especificado en la información disponible).
- Latencia: no disponible de forma independiente al hardware de la prueba.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Formato |
|---|---|---|---|---|---|
| houla-eddie-2b | 1,88 B | 8192 | Iron Maiden (hechos y letras originales) | Apache 2.0 | GGUF |
| Qwen/Qwen3.5-2B (base) | ~2 B | no disponible | Propósito general | Apache 2.0 | safetensors |
| mistral-small-latest (profesor) | no disponible | no disponible | Propósito general | no disponible | API |

La comparación con benchmarks frente a alternativas no está disponible: la model card no publica resultados de MMLU, HumanEval ni GSM8K, ni compara con otros ajustes temáticos. El modelo base Qwen3.5-2B es la referencia natural, ya que houla-eddie-2b hereda su arquitectura y licencia y solo cambia el comportamiento tras el LoRA.

## Limitaciones y advertencias

- Modelo pequeño: puede confundir fechas, formaciones o listas de canciones y afirmarlas con seguridad; hay que verificar los hechos antes de confiar en ellos.
- Las canciones imitan un estilo; no son letras de la banda ni deben presentarse como tales.
- Solo soporta inglés; no hay capacidades multilingües documentadas.
- El razonamiento está desactivado por diseño (la plantilla nunca abre bloques de etiquetas think), lo que limita tareas que requieran cadena de pensamiento.
- No hay tool calling, visión ni soporte de agentes documentado.
- La decodificación especulativa con la cabeza MTP no aporta aceleración apreciable en la prueba del autor (×1,00); conviene medirla en el hardware propio antes de adoptarla.
- El fichero combinado con la cabeza MTP integrada puede ser rechazado por herramientas que no reconocen cabezas MTP.
- Proyecto de fan no oficial, sin afiliación ni respaldo de Iron Maiden ni de su representación; la licencia Apache 2.0 cubre el código y los pesos, pero el uso comercial de contenido temático sobre la banda puede requerir consideraciones adicionales de marcas y derechos.
- Riesgo de alucinación en datos biográficos y discográficos, agravado por el entrenamiento sobre respuestas destiladas de un modelo profesor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/houlahoula/houla-eddie-2b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- llama.cpp (repositorio del runtime recomendado): no disponible en la información proporcionada
- Paper o blog del autor: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
