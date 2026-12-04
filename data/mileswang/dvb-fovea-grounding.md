# mileswang/dvb-fovea-grounding

## Resumen

DVB-Fovea es un marco de inferencia «training-free» (sin entrenamiento adicional) para el anclaje visual de elementos de interfaz gráfica (GUI grounding) en pantallas de alta resolución (2K-5K). Lo desarrolla el usuario mileswang y se publica bajo licencia MIT. No se trata de un modelo de pesos nuevos, sino de una metodología de orquestación que combina varios modelos de visión-lenguaje existentes (Qwen3.8-27B, Holo1.5-3B y Qwen3.5-9B) mediante un esquema de «sacadas foveales» a resolución nativa 1:1 y un consenso espacial entre propuestas.

El problema que aborda es la localización precisa de iconos y controles en capturas de escritorio de muy alta resolución, donde los modelos VLM convencionales pierden detalle al reescalar la imagen. La innovación central es el «Cross-Model Foveal Saccade»: un VLM general navega semánticamente a nivel macro y un especialista ligero en GUI (Holo1.5-3B, afinado con GRPO) localiza el icono a nivel micro, recortando una región foveal del 36% a resolución nativa alrededor de la primera propuesta.

El resultado declarado es un 74,38% de precisión micro-promedio en el benchmark oficial completo ScreenSpot-Pro (1.581 muestras), con un error mediano de 6,0 píxeles, ejecutándose íntegramente en hardware de consumo local (una RTX 4090 de 24 GB y un Mac Mini de 24 GB) sin llamadas a API en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marco de orquestación multi-modelo (no es un modelo único); combina VLM transformer densos con recorte foveal 1:1 y consenso espacial no paramétrico |
| Parametros totales | No disponible como modelo único; componentes: Qwen3.8-27B, Qwen3.5-9B, Holo1.5-3B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (Qwen3.8-27B), bf16 (Holo1.5-3B), 4-bit MLX (Qwen3.5-9B) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No disponible (el repositorio contiene scripts y resultados; los pesos se obtienen de los modelos base) |

## Arquitectura y entrenamiento

DVB-Fovea no entrena pesos propios: es un pipeline de inferencia que coordina tres modelos preexistentes. El primer componente es un VLM macro (Qwen3.8-27B en Q4_K_M sobre RTX 4090) que genera una vista general a 2560 px y una segunda pasada sobre un recorte foveal nativo 1:1 del 36% de la pantalla. El segundo es un especialista en GUI afinado con GRPO (Holo1.5-3B en bf16 sobre CUDA o Apple MPS), que además recibe un recorte «cross-fovea» centrado en la propuesta del VLM macro. El tercer componente es un VLM ligero (Qwen3.5-9B en 4-bit MLX sobre Mac Mini) que aporta propuestas adicionales.

La fusión final se realiza mediante «Spatial Kernel Consensus», un método no paramétrico que agrupa las cinco propuestas ponderadas por pesos fijos (p27_1: 2,2; ph_c: 1,6; ph_1: 1,3; p27_0: 1,2; p9_1: 1,1) y calcula el centroide ponderado del clúster con mayor soporte espacial, con un radio de kernel R=20 px. Este paso se ejecuta en CPU en menos de 1 ms y, según la ablación del autor, es insensible al radio (74,0%-74,57% para R entre 15 y 30 px). El autor documenta que los jueces VLM «self-judge» sin anclaje degradan la precisión (78,0% → 71,3% en N=150), por lo que prescinde de ellos.

## Capacidades

- Anclaje visual de elementos GUI (texto e iconos) en capturas de escritorio de 2K-5K.
- Localización a resolución nativa 1:1 mediante recortes foveales del 36% de la pantalla.
- Navegación semántica macro combinada con localización micro de iconos.
- Fusión de propuestas multi-modelo mediante consenso espacial no paramétrico.
- Ejecución completamente local sin llamadas a API en la nube.
- Soporte de reanudación de inferencia (`--resume`) en los scripts de evaluación.
- Compatibilidad con backends Ollama, OpenAI-compatible y MLX, y con CUDA y Apple MPS.
- Generación de predicciones por lotes sobre el benchmark ScreenSpot-Pro completo.

## Casos de uso

- Automatización de escritorio (computer-use agents): el pipeline localiza con precisión de píxel el control que debe pulsar un agente, lo que permite construir agentes que operan sobre aplicaciones de escritorio reales en resoluciones 4K sin depender de la nube.
- Evaluación de modelos de GUI grounding: los scripts incluidos permiten reproducir el benchmark ScreenSpot-Pro completo (1.581 muestras) y comparar el rendimiento de distintos VLM base con y sin las técnicas foveales.
- Asistentes de accesibilidad: localización de elementos de interfaz para guiar a usuarios con discapacidad visual sobre dónde está cada control en pantallas de alta densidad.
- Pruebas automatizadas de interfaz (QA): anclaje de elementos por instrucción en lenguaje natural para generar clics sintéticos en pipelines de test de aplicaciones de escritorio.
- Investigación en técnicas training-free: el repositorio sirve como banco de pruebas reproducible para estudiar sacadas foveales y consenso espacial sin reentrenar modelos.
- Despliegue en hardware de consumo: equipos con una RTX 4090 y un Mac Mini pueden ejecutar el pipeline completo en local, útil para entornos con requisitos de privacidad que impiden enviar capturas de pantalla a servicios externos.
- Extracción de datos de aplicaciones legacy: localización de campos y botones en software de escritorio antiguo para automatizar flujos de trabajo repetitivos.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el benchmark oficial ScreenSpot-Pro completo (N=1.581):

| Modelo / pipeline | S0 (global) | + Self-Fovea S1 | + Cross-Fovea / consenso | Ganancia neta |
|---|---|---|---|---|
| Qwen3.5-9B-4bit | 50,66% | 57,69% | — | +7,03 pp |
| Holo1.5-3B | 51,93% | 58,76% | 63,00% (27B_S0 → Holo1.5-3B) | +11,07 pp |
| Qwen3.8-27B | 67,36% | 72,74% | — | +5,38 pp |
| DVB-Fovea (5 propuestas, R=20 px) | — | — | 74,38% (1.176/1.581) | +7,02 pp vs 27B bruto |
| Unión oráculo de 3 modelos | — | — | 85,58% (1.353/1.581) | — |

Desglose por dominio (74,38%, N=1.581):

| Dominio | Muestras | Texto | Icono | Media |
|---|---|---|---|---|
| Office | 230 | 92,66% | 75,47% | 88,70% |
| Dev | 299 | 92,21% | 63,45% | 78,26% |
| OS | 196 | 83,18% | 64,04% | 74,49% |
| Scientific | 254 | 86,11% | 55,45% | 72,83% |
| Creative | 341 | 81,82% | 49,65% | 68,33% |
| CAD | 261 | 74,11% | 43,75% | 66,67% |
| Global (micro-media) | 1.581 | 84,65% (977) | 57,78% (604) | 74,38% |

Por tamaño del objetivo: tiny (≤24 px, n=835) 71,26%; small (24-40 px, n=502) 77,69%; medium (>40 px, n=244) 78,28%. Error mediano de centro: 6,0 px en capturas nativas de 2K-5K.

## Requisitos de hardware

- VRAM estimada: el pipeline completo requiere aproximadamente 24 GB en la GPU principal (RTX 4090) para Qwen3.8-27B en Q4_K_M y Holo1.5-3B en bf16, más un Mac Mini de 24 GB para Qwen3.5-9B en 4-bit MLX.
- GPU recomendadas: RTX 4090 (24 GB) como componente principal; Apple MPS como alternativa para el especialista Holo1.5-3B.
- Cabe en GPU de consumo: sí, según el autor, con una RTX 4090 más un Mac Mini; no se documentan requisitos para GPUs de menor VRAM.
- Opciones de despliegue: Ollama (backend para el VLM macro), servidor OpenAI-compatible o MLX (para el VLM secundario), CUDA y Apple MPS (para Holo1.5-3B).
- Latencia y throughput: el consenso espacial se ejecuta en menos de 1 ms en CPU; no se publican cifras de latencia extremo a extremo ni de throughput del pipeline completo.

## Comparativa con modelos similares

| Sistema | Enfoque | Precisión ScreenSpot-Pro (N=1.581) | Licencia | Hardware |
|---|---|---|---|---|
| DVB-Fovea | Orquestación training-free multi-modelo | 74,38% | MIT | 1× RTX 4090 + 1× Mac Mini |
| Qwen3.5-122B-A10B | VLM bruto de gran escala | 70,4% | No disponible | No disponible |
| Holo1.5-72B | Especialista GUI de gran escala | 63,25% | No disponible | No disponible |
| Holo1.5-3B (base) | Especialista GUI ligero | 51,93% | No disponible | GPU de consumo |
| Qwen3.8-27B (base) | VLM general denso | 67,36% | No disponible | RTX 4090 (Q4_K_M) |

## Limitaciones y advertencias

- El repositorio no publica pesos propios: depende de modelos base de terceros cuyas licencias deben verificarse por separado para uso comercial.
- El pipeline requiere coordinar varios modelos y backends heterogéneos (Ollama, MLX, CUDA/MPS), lo que añade complejidad operativa y puntos de fallo.
- Los pesos fijos de fusión y el radio del kernel (R=20 px) se validaron en ScreenSpot-Pro; su generalización a otras distribuciones de pantalla no está documentada.
- El rendimiento en iconos es notablemente inferior al de texto (57,78% frente a 84,65%), especialmente en dominios CAD y Creative.
- El error mediano de 6,0 px puede ser insuficiente para objetivos muy pequeños en pantallas de altísima densidad.
- No se documentan idiomas soportados ni sesgos conocidos; el benchmark es de escritorio y probablemente de orientación anglófona.
- No se publican cifras de latencia extremo a extremo, por lo que el coste real por inferencia en producción es incierto.
- Riesgo de alucinación inherente a los VLM base: una propuesta errónea del modelo macro puede arrastrar el recorte foveal y el consenso final.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mileswang/dvb-fovea-grounding
- Leaderboard de ScreenSpot-Pro grounding: https://gui-agent.github.io/grounding-leaderboard/
- Dataset ScreenSpot-Pro en Hugging Face: https://huggingface.co/datasets/likaixin/ScreenSpot-Pro
- Modelo Holo1.5-3B: https://huggingface.co/Hcompany/Holo1.5-3B
