# fansic04/craftax-cl-at-policies

## Resumen

Craftax CL-AT · Final policies es una colección de seis checkpoints de políticas de aprendizaje por refuerzo entrenadas para resolver tareas del entorno Craftax, un benchmark de agentes basado en el juego Crafter. Los desarrolla el usuario fansic04 y se publican como artefactos de un experimento de investigación sobre tokenización adaptativa (CL-AT) aplicada a políticas de agente, no como un modelo de lenguaje generativo de propósito general. El repositorio acompaña a un informe y a un repositorio de código que contiene la arquitectura, el vocabulario BPE de 2.048 tokens y los comandos de reproducción.

El interés del artefacto es metodológico: compara tres arquitecturas de política (GPT-2 con BPE, H-Net y un híbrido H-Net con núcleo GPT-2) antes y después de un ajuste con PPO, e incluye una variante con pérdida de ratio como regularizador. Los resultados se expresan como número de episodios en los que el agente alcanza su objetivo asignado, sobre conjuntos de validación (200 episodios), test zero-shot (30 episodios) y mapas retenidos (100 episodios).

Se trata de un artefacto de investigación de pequeño tamaño (0,1 GB) y con una sola semilla de entrenamiento, por lo que sus conclusiones son indicativas y no generalizables. No es un modelo de lenguaje: es un conjunto de pesos de política para un entorno concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Políticas basadas en GPT-2 con BPE, H-Net e híbrido H-Net con núcleo GPT-2 (según variante) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (vocabulario BPE de 2.048 tokens; chunks con objetivo de cuatro posiciones de byte en la variante con ratio) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | archivos PyTorch (.pt) con cargador de política personalizado del proyecto |

## Arquitectura y entrenamiento

El experimento compara tres familias de política: GPT-2 estándar con tokenización BPE, H-Net (una arquitectura de red jerárquica) y una variante híbrida que combina H-Net con un núcleo GPT-2. Sobre estas políticas se aplica ajuste con PPO, con 229.376 pasos de entorno por ejecución. Una de las variantes añade una pérdida de ratio como regularizador, con coeficiente 0,03 y un objetivo de cuatro posiciones de byte por chunk. Existen además variantes "grid-aware" que fuerzan fronteras en celdas del mapa.

El vocabulario BPE es de 2.048 tokens. Los conjuntos de validación, test zero-shot y mapas retenidos usan semillas distintas. El entrenamiento se realizó con una única semilla, lo que limita la generalización de las conclusiones. El repositorio de código asociado contiene la arquitectura, el entorno y el informe completo.

## Capacidades

- Ejecución de políticas de agente en el entorno Craftax (tareas con objetivo asignado).
- Comparación de arquitecturas de política (GPT-2, H-Net, híbrido) bajo el mismo protocolo de evaluación.
- Ajuste con PPO y variante con regularizador de ratio.
- Variantes grid-aware con fronteras forzadas en celdas del mapa.
- Tokenización adaptativa mediante BPE de 2.048 tokens.
- No soporta generación de texto libre, tool calling, agentes multi-paso generales ni capacidades multilingües más allá del inglés del entorno.

## Casos de uso

- Investigación en aprendizaje por refuerzo: reproducir el experimento CL-AT sobre Craftax usando los checkpoints y los comandos del repositorio para comparar arquitecturas de política.
- Estudio de tokenización adaptativa: analizar cómo afecta el vocabulario BPE de 2.048 tokens y las fronteras grid-aware al rendimiento del agente en mapas con estructura de rejilla.
- Evaluación de regularizadores en PPO: usar la variante con pérdida de ratio (coeficiente 0,03) como referencia para estudiar estabilidad y generalización del ajuste.
- Baseline para nuevos agentes en Craftax: emplear los checkpoints como punto de partida o comparación en experimentos propios con el mismo entorno y semillas.
- Docencia y divulgación: ilustrar el flujo completo de entrenamiento y evaluación de políticas en un benchmark de agentes con código y artefactos publicados.
- Reproducibilidad de artefactos: verificar hashes con SHA256SUMS.txt y ejecutar scripts/artifacts.py y scripts/reproduce.py para validar los resultados del informe.

## Benchmarks y rendimiento

Resultados publicados en la model card (número de episodios en los que el agente alcanza su objetivo):

| Checkpoint | Política | Validación / 200 | Test / 30 | Retenido / 100 |
|---|---|---:|---:|---:|
| gpt2-pre.pt | GPT-2 con BPE | 123 | 13 | 53 |
| hnet-pre.pt | H-Net | 95 | 14 | 51 |
| hybrid-pre.pt | H-Net con núcleo GPT-2 | 116 | 23 | 50 |
| gpt2-ppo.pt | GPT-2 tras PPO | 144 | 23 | 66 |
| hybrid-ppo.pt | Híbrido tras PPO | 148 | 21 | 72 |
| hybrid-ppo-ratio.pt | Híbrido tras PPO con pérdida de ratio | 141 | 23 | 67 |

No se han publicado resultados de benchmarks estándar de modelos de lenguaje (MMLU, HumanEval, GSM8K) en la información disponible, ya que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio completo ocupa 0,1 GB, por lo que los pesos individuales son pequeños y caben en cualquier GPU consumer.
- GPU recomendadas: no disponible; por el tamaño del artefacto, una GPU consumer moderna (por ejemplo, RTX 3060 o superior) es suficiente para cargar los checkpoints.
- Cabe en GPU consumer: sí, dado el tamaño del repositorio (0,1 GB).
- Opciones de despliegue: cargador de política personalizado del proyecto (archivos .pt); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Craftax CL-AT (este) | Políticas RL para Craftax | no disponible | no disponible | no disponible | Hugging Face + GitHub |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Una sola semilla de entrenamiento: los resultados no son generalizables estadísticamente.
- Conjuntos de test pequeños (30 episodios en test zero-shot), lo que aumenta la varianza de las métricas.
- Licencia no especificada: no hay autorización explícita para uso comercial ni condiciones de redistribución.
- Sesgos conocidos: no documentados; al ser un entorno de juego, los sesgos del dominio no se han analizado.
- Riesgo de alucinación: no aplica como modelo generativo, pero las políticas pueden fallar en mapas fuera de distribución.
- Idiomas: solo inglés (etiqueta del repositorio).
- Es un artefacto de investigación, no un producto listo para producción; requiere el cargador personalizado y la verificación de hashes antes de cargar los archivos.
- No se documentan cuantizaciones ni formatos alternativos a PyTorch.

## Enlaces

- Hugging Face: https://huggingface.co/fansic04/craftax-cl-at-policies
- Dataset: https://huggingface.co/datasets/fansic04/craftax-cl-at
- Repositorio de código: https://github.com/AnastasiayA26/CL-AT-Craftax
- Logs y rutas del experimento: https://github.com/AnastasiayA26/CL-AT-Craftax/blob/main/ARTIFACTS.md
- Checksums: SHA256SUMS.txt (en el repositorio de Hugging Face)
