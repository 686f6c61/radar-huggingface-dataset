# Micrinf/Muse-Glimmer-1.5-30B-Trellis-2.5bit-Mac

## Resumen

Muse-Glimmer-1.5-30B-Trellis-2.5bit-Mac es una cuantización de 2,5 bits por peso del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario Micrinf y optimizada específicamente para Apple Silicon. Emplea codificación trellis (tail-biting) por capas, con asignación variable entre 1,5 y 5 bits según el error medido en cada matriz, lo que reduce los pesos de texto a 8,7 GB. El repositorio completo ocupa 12,1 GB e incluye un modelo borrador DFlash 2 cuantizado a 3 bits para decodificación especulativa.

El modelo base es un transformer denso de 30.000 millones de parámetros que procesa imagen y texto (pipeline image-text-to-text) y que siempre razona antes de responder, con niveles de pensamiento low, medium, high y xhigh. Su interés radica en que permite ejecutar un modelo denso de 30B en un MacBook Air de 32 GB con M5, con una ventana de contexto por defecto de 256K tokens y hasta 1M tokens, algo inviable con cuantizaciones convencionales de mayor tamaño.

La relevancia práctica está en la eficiencia: según las mediciones del autor, la cuantización mantiene una divergencia KL de 0,105 respecto al BF16 original y un 87,6 % de coincidencia en el token de primer rango, con velocidades de 28,6 tok/s en inglés, 19,8 tok/s en coreano y 39,9 tok/s en código sobre un M5 MacBook Air de 32 GB. No obstante, el formato es propietario de la aplicación Micrinf y no es compatible con LM Studio, Ollama ni llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (texto + imagen), con codificacion trellis en pesos |
| Parametros totales | 30B (modelo base Muse-Glimmer-1.5-30B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 256K tokens por defecto; hasta 1M tokens con Micrinf v0.6.1 o superior |
| Tipos de cuantizacion | Trellis 2,5 bits promedio en capas (rango 1,5-5 bits), cabeza de salida 5 bits, embeddings 8 bits, encoder de imagen 4 bits, borrador DFlash 2 a 3 bits, KV cache INT8 |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | Apache-2.0 (pesos cuantizados); el modelo base tiene politica de uso propia (USAGE_POLICY.md) |
| Formato de pesos | Formato propietario de Micrinf (libreria `trellis`); no compatible con GGUF ni safetensors estandar |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 30.000 millones de parámetros que procesa entradas de imagen y texto. Al ser denso, cada token activa la totalidad de los parámetros, lo que implica un coste computacional y de ancho de banda de memoria muy superior al de un MoE de tamaño similar, como señala el propio autor al compararlo con Qwen4-35B-A3B. La cuantización aplicada por Micrinf usa códigos trellis con cierre de cola (tail-biting), asignando entre 1,5 y 5 bits por matriz según el error medido, con una media de 2,5 bits. Las capas de normalización se mantienen en BF16 original, la cabeza de salida se cuantiza a 5 bits y los embeddings a 8 bits. El encoder de imagen, de 1,0 GB, usa 4 bits y solo se carga en memoria durante el procesamiento de imágenes (unos 1,8 GB adicionales).

Para la decodificación especulativa se incluye `dflash2/`, una versión cuantizada a 3 bits del modelo borrador oficial de Meta (Muse-Glimmer-1.5-30B-assistant), activada por defecto. La verificación utiliza árboles de tokens según trabajos publicados (SpecInfer, EAGLE-2, DDTree) y la referencia DFlash (arXiv 2602.06036). El autor indica que la salida en modo greedy es idéntica con y sin decodificación especulativa. Durante la lectura de entradas largas, el Neural Engine ejecuta las multiplicaciones de matrices de pesos y la GPU el resto. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base recibió RLHF o DPO.

## Capacidades

- Generación de texto conversacional en coreano e inglés, con modo de razonamiento obligatorio y cuatro niveles de intensidad de pensamiento (low, medium, high, xhigh), con límites de 2K, 8K, 16K y 32K tokens respectivamente en la aplicación Micrinf.
- Comprensión de imágenes (image-text-to-text); no admite vídeo. Una imagen grande tarda alrededor de 10 segundos en un M5 MacBook Air.
- Razonamiento matemático y generación de código, con mejor fidelidad al original que la cuantización INT4 oficial en estas áreas según las métricas KL del autor.
- Soporte de llamadas a herramientas (tool calling) y flujos de agente; el autor reporta 72,9 tok/s en una prueba de tool calling.
- Contexto largo: 256K tokens por defecto y hasta 1M tokens, con consumo de memoria de aproximadamente 17,5 GB a 256K y 23 GB a 1M (KV cache INT8).
- Decodificación especulativa integrada mediante el borrador DFlash 2.
- Procesamiento de una solicitud cada vez (sin batching concurrente).

## Casos de uso

- Asistente conversacional local en Mac: el modelo gestiona diálogos multi-turno en coreano e inglés con un contexto de 256K tokens, suficiente para mantener historiales extensos sin truncar, y funciona íntegramente en un equipo de 32 GB de memoria.
- Análisis de documentos largos: con hasta 1M tokens de contexto y un KL de 0,059 en documentos de 32K, es adecuado para resumir informes extensos o extraer información de contratos y manuales técnicos en local.
- Generación de código en estaciones de trabajo Apple Silicon: la cuantización obtiene su mejor fidelidad en código (KL 0,063, 89,7 % de coincidencia) y alcanza 39,9 tok/s, lo que permite usarlo como asistente de programación sin conexión a servicios en la nube.
- Agentes con tool calling: el soporte de llamadas a funciones y el rendimiento medido en tareas de agente (86,3 % de coincidencia con el original) lo hacen apto para automatizaciones que consultan APIs o ejecutan acciones encadenadas.
- Resolución de problemas matemáticos y razonamiento paso a paso: el modo de pensamiento configurable permite ajustar la profundidad del razonamiento, con 58,0 tok/s en pruebas de matemáticas frente a los 27,7 tok/s de la alternativa INT4 de Meta.
- Descripción y extracción de información de imágenes: el encoder de 4 bits mantiene una KL de 0,005 respecto al original y acertó los 27 hechos de las 18 imágenes de prueba, por lo que sirve para tareas de OCR ligero, clasificación visual o respuesta a preguntas sobre capturas.
- Prototipado de investigación en privacidad: al ejecutarse en local con pesos Apache-2.0, permite experimentar con un modelo denso de 30B sin enviar datos a terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible. El autor proporciona métricas de fidelidad respecto al BF16 original y velocidades de inferencia:

| Metrica | Este modelo (2,5 bits, KV INT8) | Meta INT4 (activaciones 16 bits) | Meta INT4 (config. de despliegue) |
|---|---|---|---|
| Pesos de texto | 8,71 GB | 14,36 GB | 14,36 GB |
| KL respecto al original | 0,105 | 0,092 | 0,122 |
| Coincidencia en token de primer rango | 87,6 % | 88,9 % | 86,7 % |

Desglose por dominio (KL / coincidencia):

| Dominio | Este modelo | Meta INT4 (act. 16 bits) | Meta INT4 (despliegue) |
|---|---|---|---|
| Coreano | 0,101 / 87,4 % | 0,067 / 89,1 % | 0,095 / 87,3 % |
| Ingles | 0,118 / 86,8 % | 0,060 / 90,2 % | 0,083 / 88,3 % |
| Codigo | 0,063 / 89,7 % | 0,110 / 88,2 % | 0,152 / 85,4 % |
| Matematicas | 0,068 / 89,3 % | 0,114 / 87,6 % | 0,158 / 84,9 % |
| Agente | 0,169 / 86,3 % | 0,182 / 85,6 % | 0,217 / 82,8 % |
| Conversacion | 0,166 / 82,3 % | 0,217 / 81,3 % | 0,291 / 76,1 % |
| Documento largo (32K) | 0,059 / 89,9 % | 0,030 / 92,6 % | 0,042 / 91,5 % |

Velocidad en un M5 MacBook Air de 32 GB (sin ventilador, frío, greedy, pensamiento low, 512 tokens generados): 28,6 tok/s en inglés, 19,8 tok/s en coreano y 39,9 tok/s en código. Lectura de entrada: 419 tok/s con 2K tokens y 4190 tok/s con 20K tokens.

Comparación aproximada con muse-inference 0.1.0rc6 sobre Muse-Glimmer-1.5-30B-ExecuTorch `metal-int4-text` (16,25 GB), en tok/s:

| Tarea | muse-inference INT4 | Este modelo (12 GB) |
|---|---|---|
| Coreano | 13,2 | 15,9 |
| Ingles | 17,0 | 36,3 |
| Codigo | 28,6 | 33,1 |
| Matematicas | 27,7 | 58,0 |
| Resumen de texto largo | 30,2 | 37,8 |
| Tool calling | 35,3 | 72,9 |

## Requisitos de hardware

- Memoria: mínimo 32 GB de RAM unificada; el texto ocupa 8,7 GB y el repositorio completo 12,1 GB en disco (unos 13 GB libres recomendados).
- Contexto: aproximadamente 17,5 GB de memoria con 256K tokens y 23 GB con 1M tokens, usando KV cache INT8. El autor indica que los contextos superiores a 256K no están probados.
- Hardware mínimo: Apple M5 o posterior con macOS 26. Funciona en un M5 MacBook Air de 32 GB, aunque el autor recomienda Macs con más núcleos de GPU y ancho de banda de memoria por ser un modelo denso.
- No hay soporte para GPU NVIDIA, AMD ni CPU x86: el formato está ligado a Apple Silicon (Metal y Neural Engine).
- Despliegue: exclusivamente mediante la aplicación Micrinf v0.6.0 o superior (instalable con Homebrew: `brew tap micrinf/tap && brew trust micrinf/tap && brew install --cask micrinf`), con API compatible con OpenAI. No es compatible con vLLM, llama.cpp, Ollama, TGI ni LM Studio.
- Latencia y throughput: 28,6 tok/s (inglés), 19,8 tok/s (coreano) y 39,9 tok/s (código) en M5 MacBook Air de 32 GB; lectura de entrada de 419 tok/s a 2K tokens y 4190 tok/s a 20K tokens; una imagen grande tarda unos 10 segundos.
- Procesamiento secuencial: una solicitud cada vez, sin concurrencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Trellis-2.5bit-Mac | 30B densos | 256K (hasta 1M) | Apache-2.0 | Solo app Micrinf en Apple Silicon | 8,7 GB de pesos de texto, 12,1 GB totales |
| Muse-Glimmer-1.5-30B-ExecuTorch `metal-int4-text` | 30B densos | no disponible | no disponible | Mac, muse-inference | 16,25 GB; 13,2-35,3 tok/s en las pruebas del autor |
| Meta INT4 oficial (act. 16 bits) | 30B densos | no disponible | no disponible | no disponible | 14,36 GB; mejor KL en coreano, inglés y documentos largos |
| Qwen4-35B-A3B (MoE) | 35B totales / 3B activos | no disponible | no disponible | no disponible | Citado por el autor como referencia de MoE con menor coste por token |

No se dispone de datos de benchmarks estandar que permitan comparar el rendimiento en tareas como MMLU o HumanEval con modelos de la misma categoría.

## Limitaciones y advertencias

- Formato propietario: los pesos solo se abren en la aplicación Micrinf; no hay soporte para herramientas estándar como LM Studio, Ollama, llama.cpp o vLLM, lo que limita la portabilidad y la integración en infraestructura existente.
- Exclusivo de Apple Silicon: requiere Apple M5 o posterior y macOS 26; no puede ejecutarse en GPU NVIDIA, AMD ni CPU x86.
- Modelo denso de 30B: el coste computacional y de ancho de banda por token es alto; el rendimiento decae en máquinas con menos núcleos de GPU o menor ancho de banda.
- Idiomas limitados: solo coreano e inglés según la model card; no hay garantías de calidad en castellano ni en otros idiomas.
- Sesgos: no se documentan sesgos conocidos en la información disponible; al ser una cuantización del modelo base, hereda los sesgos de este.
- Alucinación: no se aportan evaluaciones de tasa de alucinación; el razonamiento obligatorio y los niveles de pensamiento pueden mitigarla parcialmente, pero no hay datos que lo confirmen.
- Calidad inferior al original en coreano, inglés y documentos largos: la KL es peor que la de Meta INT4 con activaciones de 16 bits en esos dominios (0,101 frente a 0,067 en coreano; 0,118 frente a 0,060 en inglés).
- Contexto superior a 256K no probado: aunque se anuncia soporte hasta 1M tokens, el autor advierte de que no se ha validado.
- Sin procesamiento concurrente: solo atiende una solicitud cada vez, lo que impide usarlo como servidor multiusuario.
- Sin soporte de vídeo: solo acepta imágenes.
- Licencia: los pesos cuantizados son Apache-2.0, pero el modelo base tiene una política de uso (USAGE_POLICY.md) que debe revisarse antes de un uso comercial; los cambios respecto al original se detallan en NOTICE.
- Datos de rendimiento limitados: las métricas de calidad provienen únicamente del autor y se basan en KL y coincidencia de token, no en benchmarks estandar; las comparaciones con Meta INT4 se hicieron mediante simulación de formatos, no con ejecución real.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Micrinf/Muse-Glimmer-1.5-30B-Trellis-2.5bit-Mac
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo borrador oficial: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Modelo ExecuTorch para Mac: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-ExecuTorch
- Repositorio de la aplicación Micrinf: https://github.com/Micrinf/micrinf
- Releases de Micrinf: https://github.com/Micrinf/micrinf/releases
- Perfil del autor: https://github.com/guswns531
- Paper DFlash: arXiv 2602.06036
- Politica de uso del modelo base: USAGE_POLICY.md (en el repositorio del modelo base)
- Cambios respecto al original: NOTICE (en el repositorio de este modelo)
