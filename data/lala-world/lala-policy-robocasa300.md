# LaLa-World/lala-policy-robocasa300

## Resumen

LaLa-Policy (RoboCasa, MimicGen) es un checkpoint de política robótica derivado de LaLa-World, un modelo de mundo latente presentado en el artículo "LaLa-World: Scaling Latent World Models with Natural Language Actions" (arXiv:2610.27851). Lo desarrolla el equipo LaLa-World y está diseñado para control robótico visual-motor: dado un contexto de observaciones visuales (vistas izquierda, derecha y muñeca) predice de forma conjunta un bloque de acciones y la representación visual futura del entorno.

El modelo parte del backbone LaLa-World, compuesto por un codificador de visión SigLIP2-So400M/14 y un predictor de 24 capas basado en Qwen3.5. Sobre esa base se añade una cabeza de acciones de flow-matching (el DiT de Isaac-GR00T) que genera bloques de 32 acciones. La variante robocasa300 se ha afinado con 300 demostraciones MimicGen por tarea del benchmark RoboCasa, durante 3 épocas y con batch global 256 sobre 8 GPU H100.

Su relevancia radica en la combinación de modelo de mundo latente y política de acción en un único artefacto, lo que permite tanto ejecutar control robótico como decodificar las "imaginaciones" visuales del modelo para inspeccionar sus predicciones. La licencia es no comercial (CC BY-NC 4.0), lo que restringe su uso en producción comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de mundo latente + política VLA: codificador SigLIP2-So400M/14, predictor transformer de 24 capas (Qwen3.5), cabeza de acciones flow-matching (DiT de Isaac-GR00T) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (bloque de acciones de 32 pasos; contexto de observaciones no especificado) |
| Tipos de cuantización | no disponible (checkpoint en `.pth.tar`, pensado para PyTorch) |
| Idiomas soportados | no disponible (modelo orientado a visión y acción, no a texto) |
| Licencia | CC BY-NC 4.0 (no comercial) |
| Formato de pesos | PyTorch (`lala-policy-robocasa300.pth.tar`); decodificador separado en `.pt` |

## Arquitectura y entrenamiento

LaLa-Policy combina tres componentes: un codificador visual SigLIP2-So400M/14 que procesa las vistas izquierda, derecha y de muñeca; un predictor de 24 capas basado en Qwen3.5 que opera en el espacio latente del modelo de mundo; y una cabeza de acciones de flow-matching basada en el DiT de Isaac-GR00T que emite bloques de 32 acciones. El modelo se inicializa desde `lala-world-siglip2-so400m` (`meta.init_from`) y se afina como política que predice conjuntamente el bloque de acciones y la representación visual futura.

El entrenamiento de este checkpoint usa el conjunto RoboCasa con 300 demostraciones MimicGen por tarea, 3 épocas, batch global 256 y 8 GPU H100. La evaluación sigue el protocolo Cosmos Policy: 24 tareas, 50 episodios por tarea y 5 escenas retenidas. El decodificador de fotogramas imaginados (`lala-decoder-siglip2-so400m.pt`) es un artefacto aparte que permite visualizar las predicciones latentes del modelo de mundo.

## Capacidades

- Control robótico visual-motor a partir de observaciones multi-vista (izquierda, derecha, muñeca).
- Predicción conjunta de bloques de acciones de 32 pasos y de la representación visual futura (modelo de mundo latente).
- Decodificación de fotogramas "imaginados" mediante el decodificador SigLIP2-So400M asociado.
- Generalización a escenas retenidas dentro del protocolo de evaluación Cosmos Policy.
- Ejecución en simuladores RoboCasa mediante los scripts de evaluación del repositorio.
- No se documentan capacidades de texto, tool calling, agentes conversacionales ni multilingüismo.

## Casos de uso

- Evaluación de políticas VLA en RoboCasa: ejecutar `run_robocasa_all.sh` con 24 tareas y 50 episodios por tarea para medir la tasa de éxito en escenas retenidas.
- Investigación en modelos de mundo latente: usar la predicción de representaciones visuales futuras para estudiar la planificación implícita del modelo.
- Análisis de imaginación visual: decodificar fotogramas con `--save-imagine N --decoder-ckpt lala-decoder-siglip2-so400m.pt` para inspeccionar qué anticipa el modelo antes de actuar.
- Aprendizaje por imitación con pocas demostraciones: servir como referencia de afinado con 300 demostraciones MimicGen por tarea en entornos domésticos simulados.
- Comparación de checkpoints: contrastar con `lala-policy-robocasa50` y `lala-policy-libero` para estudiar el efecto del volumen de datos y del dominio en el rendimiento.
- Reproducción de resultados académicos: replicar el protocolo Cosmos Policy en 8 GPU H100 para validar cifras publicadas.
- Base para transferencia a nuevos dominios robóticos: partir del backbone LaLa-World e inicializar políticas en otras tareas mediante `meta.init_from`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card describe el protocolo de evaluación (24 tareas, 50 episodios, 5 escenas retenidas) pero no incluye cifras de tasa de éxito ni comparaciones numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio pesa 5,2 GB, lo que sugiere que el checkpoint cabe en GPU de consumo con precisión completa o mixta, pero no se confirma.
- GPU recomendadas: el entrenamiento se realizó en 8 x H100; para inferencia no se especifica.
- GPU de consumo: no confirmado; el tamaño del repositorio es compatible con GPUs de 24 GB o más, pero no hay datos oficiales.
- Opciones de despliegue: scripts de evaluación del repositorio LaLa-World (`evals/lala_policy/`), simuladores RoboCasa en entornos virtuales separados instalados con `scripts/install_sim_envs.sh`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LaLa-Policy RoboCasa300 | no disponible | no disponible | RoboCasa (300 demos/tarea) | CC BY-NC 4.0 | Hugging Face |
| LaLa-Policy RoboCasa50 | no disponible | no disponible | RoboCasa (50 demos/tarea) | CC BY-NC 4.0 | Hugging Face |
| LaLa-Policy LIBERO | no disponible | no disponible | LIBERO | CC BY-NC 4.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos checkpoints ni frente a otras políticas VLA en la información proporcionada.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: prohíbe el uso comercial sin autorización expresa del titular.
- Entrenado exclusivamente en RoboCasa con demostraciones MimicGen; la generalización fuera de ese dominio no está documentada.
- No se especifican sesgos conocidos, pero al ser un modelo entrenado en simulación hereda las limitaciones del simulador y del dataset.
- Riesgo de alucinación visual: las representaciones futuras predichas pueden divergir de la realidad física; el decodificador solo muestra una aproximación.
- No hay información sobre robustez ante cambios de iluminación, oclusiones o variaciones de cámara fuera de las escenas retenidas del benchmark.
- Requiere el stack completo del repositorio (simuladores en venvs separados) para su evaluación; no es un modelo desplegable de forma autónoma con herramientas estándar.
- No soporta entrada de texto ni instrucciones en lenguaje natural; es una política puramente visual-motora.
- El checkpoint actualizado en noviembre de 2026 no incluye changelog ni notas de versión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LaLa-World/lala-policy-robocasa300
- Artículo: https://huggingface.co/papers/2610.27851
- Página del proyecto: https://june-page.github.io/lala-world/
- Repositorio GitHub: https://github.com/junha1125/LaLa-World
- README de evaluación: https://github.com/junha1125/LaLa-World/blob/main/evals/lala_policy/README.md
- Decodificador: https://huggingface.co/LaLa-World/lala-decoder-siglip2-so400m
- Checkpoint LIBERO: https://huggingface.co/LaLa-World/lala-policy-libero
- Checkpoint RoboCasa50: https://huggingface.co/LaLa-World/lala-policy-robocasa50
- Isaac-GR00T: https://github.com/NVIDIA/Isaac-GR00T
