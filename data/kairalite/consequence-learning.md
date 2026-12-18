# Kairalite/consequence-learning

## Resumen

Consequence-learning es un paquete de cinco checkpoints de políticas visuales entrenadas desde cero para tareas de manipulación robótica simulada (Push-T y Cube-Single). Lo desarrolla Kairalite (Kai Yin) y se publica con licencia Apache 2.0. No es un modelo de lenguaje: cada checkpoint es una política determinista que emite un único comando (coordenadas XY y señal STOP) por observación, alimentada por una imagen RGB, telemetría del actuador, el comando previo y una pose objetivo.

La arquitectura combina un extractor ResNet-18 con dos bloques de 512 de ancho basados en Gated DeltaNet-2 y GRU. El entrenamiento utiliza un optimizador propio derivado de NorMuon (variante de Muon con normalización para matrices rectangulares). Los datos provienen de demostraciones de PhysiCalWorld en el simulador Push-T de Diffusion Policy (9.139 demostraciones, 135 posiciones de centro de masa) y de demostraciones generadas con OGBench para Cube-Single (1.024 éxitos), evaluadas sobre 50 tareas de H-JEPA.

Su relevancia es metodológica: compara supervisión de comando puro frente a supervisión con cinemática del sucesor y con predicción del siguiente fotograma RGB bajo el mismo presupuesto de actualizaciones, y publica los resultados intermedios y finales. El repositorio ocupa 0,8 GB y los cinco checkpoints suman 751 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 + 2 bloques Gated DeltaNet-2/GRU de ancho 512 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política por observación, sin ventana de texto) |
| Tipos de cuantizacion | no disponible (solo state dict en PyTorch, sin exportaciones GGUF/ONNX publicadas) |
| Idiomas soportados | no aplica (modelo de control visual, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 (código y pesos); paper y figuras originales CC BY 4.0 |
| Formato de pesos | PyTorch state dict (`.pt`), carga con `torch.load(..., weights_only=True)` |

## Arquitectura y entrenamiento

Cada política procesa una observación visual mediante un ResNet-18 y pasa las características por dos bloques de 512 unidades construidos con Gated DeltaNet-2 (Hatamizadeh, Choi y Kautz) y celdas GRU. La capa, los kernels, la caché y la normalización fusionada provienen de Flash Linear Attention v0.6.1. Las dos tareas (Push-T y Cube-Single) comparten el mismo diseño de pila y se entrenan desde cero, sin pesos preentrenados.

El optimizador es una implementación en PyTorch de una variante de NorMuon (Li et al.), construida sobre Muon de Keller Jordan y con aportaciones de modded-nanogpt sobre normalización de matrices rectangulares. Los cinco checkpoints cubren distintos regímenes de supervisión: `pusht-command.pt` (solo XY y STOP, 5.120 actualizaciones), `pusht-kinematics.pt` (XY, STOP y cinemática del sucesor, 5.120), `pusht-rgb-5120.pt` (XY, STOP y siguiente RGB con presupuesto emparejado, 5.120), `pusht-rgb.pt` (misma configuración, 8.192 actualizaciones) y `cube.pt` (acción, STOP, telemetría del sucesor y siguiente RGB, 256 actualizaciones). El manifiesto incluye tamaños, digests SHA-256 y pasos de entrenamiento de cada fichero.

## Capacidades

- Control robótico visual determinista: emite un comando por observación, sin muestreo estocástico.
- Tareas de empuje 2D (Push-T) con objetivo de pose y cobertura superior al 95 % del objetivo.
- Tareas de manipulación 3D simulada (Cube-Single) con radio de éxito de 4 cm.
- Consumo de múltiples modalidades de entrada: imagen RGB, telemetría del actuador, comando previo y pose o imagen objetivo.
- Supervisión auxiliar de mundo: los checkpoints `pusht-rgb*` y `cube.pt` se entrenaron prediciendo el siguiente fotograma RGB; `pusht-kinematics.pt` predice cinemática del sucesor.
- Sin soporte de tool calling, agentes multi-paso, razonamiento textual ni capacidades multilingües: no es un modelo de lenguaje.
- Rechazo de peticiones prematuras de STOP mediante el evaluador del entorno.

## Casos de uso

- Control de empuje 2D en simulación: usar `pusht-kinematics.pt` como política de referencia en el simulador Push-T de Diffusion Policy para reproducir los 150 objetivos alcanzados sobre 15 posiciones reservadas, con seis veces la longitud de demostración permitida.
- Estudio de supervisión auxiliar: comparar `pusht-command.pt` (50 objetivos), `pusht-kinematics.pt` (150) y `pusht-rgb.pt` (144) bajo el mismo presupuesto de actualizaciones para medir cuánto aporta la predicción del sucesor frente a la supervisión de comando puro.
- Aprendizaje de mundo visual: reutilizar los checkpoints entrenados con predicción del siguiente RGB como inicialización para experimentos de modelado de dinámica en píxeles, aprovechando que el state dict es autocontenido.
- Benchmark de manipulación en Cube-Single: desplegar `cube.pt` sobre las 50 tareas liberadas de H-JEPA, donde alcanza 50/50 objetivos dentro de 30 comandos, para validar pipelines de evaluación propios.
- Reproducción de entrenamiento: partir del repositorio acompañante y del manifiesto para reentrenar desde cero sin pesos preentrenados y verificar los resultados publicados en `results/`.
- Integración en bucles de control simulados: cargar el checkpoint en CPU con `torch.load(..., weights_only=True)` e inyectarlo en un bucle de evaluación propio que proporcione RGB, telemetría, comando previo y pose objetivo.
- Verificación de integridad en CI: usar `python -m consequence.verify_weights` contra los SHA-256 del manifiesto para auditar descargas antes de ejecutar experimentos.

## Benchmarks y rendimiento

| Modelo / checkpoint | Tarea | Supervisión | Actualizaciones | Objetivos alcanzados |
|---|---|---|---:|---:|
| `pusht-command.pt` | Push-T | XY y STOP | 5.120 | 50 / 150 |
| `pusht-kinematics.pt` | Push-T | XY, STOP y cinemática del sucesor | 5.120 | 150 / 150 |
| `pusht-rgb-5120.pt` | Push-T | XY, STOP y siguiente RGB | 5.120 | 137 / 150 |
| `pusht-rgb.pt` | Push-T | XY, STOP y siguiente RGB | 8.192 | 144 / 150 |
| `cube.pt` | Cube-Single | Acción, STOP, telemetría del sucesor y siguiente RGB | 256 | 50 / 50 |

Protocolo de Push-T: entrenamiento con 9.139 demostraciones en 135 posiciones de centro de masa; evaluación en 150 ensayos de tarea completa sobre 15 posiciones reservadas, con un límite de seis veces la longitud de demostración. Un objetivo se considera alcanzado con más del 95 % de cobertura y el evaluador rechaza peticiones prematuras de STOP. Protocolo de Cube-Single: entrenamiento con 1.024 éxitos generados por script con OGBench; evaluación sobre 50 objetivos de simulación liberados de H-JEPA, con éxito al entrar en el radio de 4 cm, independientemente de la liberación o del STOP. Las 13 coordenadas escalares no supervisadas de los modelos de comando y RGB no tienen interpretación cinemática.

## Requisitos de hardware

- Los cinco checkpoints suman 751 MB, por lo que la inferencia cabe holgadamente en CPU y en cualquier GPU consumer; no se publican requisitos mínimos de VRAM.
- El tamaño del repositorio completo es de 0,8 GB, lo que permite almacenarlo en disco local sin problemas.
- GPU recomendadas: no disponible; al tratarse de un ResNet-18 con dos bloques de 512, cualquier GPU con unos pocos GB de VRAM es suficiente en la práctica, aunque el autor no lo especifica.
- Cabe en GPU consumer: sí, por tamaño de pesos; no hay cifras oficiales de VRAM.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` con `weights_only=True`), descarga vía Hugging Face CLI con revisión fijada (`d643fd2dd24158c418e48b661afc160929b1764e`) y ejecución en los simuladores Push-T y Cube-Single según las guías del repositorio. No se publican integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Consequence-learning (Kairalite) | Política visual (ResNet-18 + Gated DeltaNet-2/GRU) | no disponible | no aplica | Push-T 150/150 (cinemática), 144/150 (RGB final); Cube-Single 50/50 | Apache 2.0 | Pesos `.pt` en Hugging Face |
| Diffusion Policy (Chi et al.) | Política visual por difusión | no disponible | no aplica | Simulador Push-T de referencia; no se comparan cifras en la información disponible | no disponible | Repositorio público |
| H-JEPA (Zhang et al.) | Modelo de mundo / conjunto de tareas | no disponible | no aplica | 50 tareas liberadas usadas como banco de evaluación | no disponible | Dataset en Hugging Face |
| PhysiCalWorld (Luo et al.) | Banco de demostraciones y evaluación | no disponible | no aplica | 9.139 demostraciones, 150 ensayos de evaluación | CC BY 4.0 (datos) | Dataset en Hugging Face |

No se han publicado resultados de benchmarks comparativos directos con modelos de la misma categoría en la información disponible; las cifras anteriores corresponden a los propios checkpoints y a los conjuntos de evaluación empleados.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona en lenguaje natural y no admite prompts conversacionales.
- Las políticas son deterministas y específicas de tarea; no se documenta generalización fuera de Push-T y Cube-Single.
- Las 13 coordenadas escalares no supervisadas de los modelos de comando y RGB carecen de interpretación cinemática, por lo que no deben usarse como estimaciones físicas.
- Todo el entrenamiento y la evaluación son en simulación; no hay evidencia publicada de transferencia a robot real.
- El modelo de Cube-Single se entrenó con solo 1.024 demostraciones y 256 actualizaciones, por lo que su robustez fuera de la distribución de esas tareas no está caracterizada.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no aplica en el sentido habitual, pero sí existe riesgo de comandos incorrectos fuera de la distribución de observaciones.
- Licencia Apache 2.0 para código y pesos, con paper y figuras originales bajo CC BY 4.0; el uso comercial está permitido con atribución según los términos de ambas licencias.
- La descarga debe fijarse a la revisión indicada y verificarse con `verify_weights`; los ficheros son únicamente state dicts, sin estado del optimizador, por lo que no sirven para reanudar entrenamiento.
- El acceso al repositorio puede requerir autenticación con `hf auth login` si se configura como privado.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y no declara idiomas ni pipeline.

## Enlaces

- Hugging Face: https://huggingface.co/Kairalite/consequence-learning
- Repositorio de código: https://github.com/chiralightsystems/consequence-learning
- Paper: https://github.com/chiralightsystems/consequence-learning/blob/main/paper/predict_the_next_frame.pdf
- Resultados registrados: https://github.com/chiralightsystems/consequence-learning/tree/main/results
- Pesos: https://huggingface.co/Kairalite/consequence-learning/tree/main
- Créditos: https://huggingface.co/Kairalite/consequence-learning/blob/main/NOTICE
- Manifiesto de pesos: https://huggingface.co/Kairalite/consequence-learning/blob/main/manifest.json
- Licencia: https://huggingface.co/Kairalite/consequence-learning/blob/main/LICENSE
- Guía Push-T: https://github.com/chiralightsystems/consequence-learning/blob/main/docs/pusht.md
- Guía Cube-Single: https://github.com/chiralightsystems/consequence-learning/blob/main/docs/cube.md
- Dataset PhysiCalWorld: https://huggingface.co/datasets/physical-world/physical-world-dataset-release
- Dataset H-JEPA: https://huggingface.co/datasets/jepa-world-models/h-jepa
- Diffusion Policy: https://github.com/real-stanford/diffusion_policy
- OGBench: https://github.com/seohongpark/ogbench
- Gated DeltaNet-2: https://arxiv.org/abs/2605.22791
- NorMuon: https://arxiv.org/abs/2510.05491
- Flash Linear Attention: https://github.com/fla-org/flash-linear-attention/tree/v0.6.1
- Muon: https://github.com/KellerJordan/Muon
- modded-nanogpt: https://github.com/KellerJordan/modded-nanogpt
- PhysiCalWorld: https://physical-world.github.io/
- Contacto: Kai@chiralight.com
