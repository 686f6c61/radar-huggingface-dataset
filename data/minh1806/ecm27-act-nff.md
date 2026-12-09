# Minh1806/ecm27-act-nff

## Resumen

ecm27-act-nff es un artefacto de despliegue para una política de control robótico (policy) entrenada con el algoritmo ACT (Action Chunking Transformer) y una variante interna denominada NFF. No es un modelo de lenguaje: se trata de un paquete que incluye los pesos entrenados (`nff1.pt`, 40 MB, paso de entrenamiento 150000), el código de inferencia y un Dockerfile que construye una imagen Linux `amd64` lista para su evaluación en el simulador Isaac Sim del track ECM2027. El autor es el usuario de Hugging Face Minh1806, que lo publica como entrega del equipo ECM-386.

El modelo se empaqueta como un cliente gRPC que se conecta al endpoint indicado en la variable de entorno `ECM27_EVAL_ENDPOINT`, gestiona lotes de entornos y reinicia el estado de cada uno al terminar su episodio. La imagen incluye PyTorch 2.14.0+cu130 y todas las dependencias de ejecución, con un tamaño comprimido de 3,3 GB (unos 6 GB descomprimida).

La relevancia es acotada: se trata de una submission de competición, no de un modelo generalista. Su interés radica en servir como referencia de empaquetado reproducible de políticas ACT para evaluación en simulación, con requisitos de recursos muy bajos (1 GB de RAM, 1 GB de VRAM, 4 núcleos de CPU).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer) con variante NFF; detalles internos no disponibles |
| Parámetros totales | no disponible (pesos de 40 MB en `nff1.pt`) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de control por pasos) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`nff1.pt`); imagen Docker `amd64` |

## Arquitectura y entrenamiento

La model card describe el artefacto como una política ACT-NFF entrenada hasta el paso 150000 y exportada mediante `policy/act_nff/export.py`, que conserva los pesos y las estadísticas de normalización y descarta el estado del optimizador. No se detalla la arquitectura interna de la red (número de capas, dimensión de embeddings, mecanismo de action chunking, etc.), ni la composición del dataset de entrenamiento, ni si se aplicaron técnicas de RLHF o ajuste fino por preferencias. El único dato de entrenamiento disponible es el número de pasos (150000).

El paquete se distribuye como imagen Docker basada en `python:3.12-slim`, con PyTorch 2.14.0+cu130 y un entrypoint que ejecuta `python -u -m policy.act_nff.run_policy --checkpoint /app/weights/nff1.pt`. El cliente se comunica por gRPC con el evaluador, procesa lotes de entornos y reinicia el estado de cada entorno al finalizar su episodio. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Control robótico por pasos en entornos de simulación compatibles con la interfaz de política del repositorio ECM2027.
- Gestión de lotes de entornos con reinicio automático de estado al terminar cada episodio.
- Comunicación mediante gRPC con el endpoint del evaluador, sin necesidad de acceso a red más allá de ese endpoint.
- Ejecución en GPU (recomendada) con reserva de 252 MiB de VRAM para un entorno, o en CPU con latencia de aproximadamente 25 ms por paso.
- No soporta tool calling, function calling, razonamiento multi-paso, capacidades multilingües ni modos de pensamiento: no es un modelo de lenguaje.
- No se documentan capacidades de visión, audio ni generación de texto.

## Casos de uso

- Evaluación en simulación Isaac Sim: el contenedor se conecta al evaluador local en `127.0.0.1:50000` y ejecuta episodios completos, lo que permite validar la política antes de enviarla a la competición.
- Reproducción de resultados de la submission ECM-386: al incluir pesos y dependencias, la imagen garantiza que cualquier evaluador obtenga el mismo comportamiento que el autor.
- Empaquetado reproducible de políticas ACT: sirve como plantilla para empaquetar otros checkpoints con `build.sh`, `Dockerfile` y `Dockerfile.dockerignore` en un contexto mínimo de 13 ficheros.
- Despliegue en entornos con GPU modesta: con 1 GB de VRAM y 1 GB de RAM, cabe en tarjetas de gama de entrada y en servidores compartidos.
- Pruebas de integración sin red: la imagen se puede ejecutar con `--network none` para verificar que carga los pesos y detecta CUDA sin dependencias externas.
- Distribución de artefactos grandes vía Hugging Face: el flujo documentado (crear repositorio privado, subir el `.tar.gz` de 3,3 GB y verificar con `docker load`) es aplicable a cualquier entrega que supere el límite de 20 MB del formulario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta métricas de recursos: 252 MiB de VRAM con un entorno, unos 390 MB de RAM, 25 ms por paso en CPU y un tamaño de imagen de 3.266.133.949 bytes comprimida.

## Requisitos de hardware

- Plataforma: Linux `amd64`.
- CPU: 4 núcleos.
- RAM: 1 GB (medido: unos 390 MB).
- GPU: 1 GPU NVIDIA recomendada; el contenedor debe arrancarse con `--gpus all`. Sin GPU, la política cae a CPU con unos 25 ms por paso.
- VRAM: 1 GB (medido: 252 MiB con un entorno).
- Driver NVIDIA: compatible con CUDA 13.0 (driver 580 o superior).
- Red: solo acceso al endpoint del evaluador (`ECM27_EVAL_ENDPOINT`).
- Despliegue: Docker con NVIDIA Container Toolkit; no se documentan opciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 25 ms por paso en CPU; no se documenta el rendimiento en GPU.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros modelos de política ACT-NFF ni referencias a alternativas comparables en la misma categoría.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe evaluarse con benchmarks de texto, código o matemáticas.
- La licencia no está declarada, por lo que el uso comercial queda sin clarificar y requiere contactar con el autor.
- El modelo está entrenado y validado únicamente en el entorno del track ECM2027; su generalización a otros simuladores o robots no está documentada.
- La imagen depende de CUDA 13.0 y de un driver NVIDIA 580 o superior; versiones anteriores no son compatibles.
- El cliente requiere acceso al endpoint del evaluador; no funciona de forma autónoma.
- No se documentan sesgos, tasas de alucinación ni limitaciones idiomáticas porque no aplican, pero tampoco se aportan métricas de robustez de la política.
- El tamaño del artefacto (3,3 GB comprimido, hasta 9,5 GB contando capas en `docker images`) puede complicar su distribución fuera de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Minh1806/ecm27-act-nff
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
