# gadzhiaskhabaliev/Calvin-SmolVLA2b

## Resumen

Calvin-SmolVLA2b es un conjunto de artefactos de investigación para el entrenamiento y la evaluación de un modelo de visión-lenguaje-acción (VLA) sobre el benchmark robótico CALVIN. Lo publica el usuario gadzhiaskhabaliev y se apoya en SmolVLM2-2.2B como columna vertebral multimodal, sobre la que se realiza un ajuste completo (sin LoRA) para predecir acciones discretizadas mediante un códec RVQ congelado. El repositorio no contiene un modelo listo para usar en producción, sino el material de un experimento reproducible: pesos del seed 0, códecs congelados, código de entrenamiento y evaluación, y mediciones del protocolo closed-loop HULC.

El objetivo declarado es permitir reproducir el seed 1 con la misma receta que el seed 0 y evaluarlo con el mismo protocolo (CALVIN D→D, SR1–SR5, AvgLen). La relevancia es acotada: sirve a quien trabaja en manipulación robótica con instrucciones en lenguaje natural y quiere una base reproducible sobre SmolVLM2, no a quien busca un modelo generalista.

Arquitectura VLA basada en SmolVLM2-2.2B, con un cabezal de acciones sobre un códec RVQ congelado y bloques BAR. El contexto, los idiomas y la cuantización no están detallados en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLA sobre SmolVLM2-2.2B con códec RVQ de acciones congelado y bloques BAR (3) |
| Parámetros totales | 2.2B (backbone SmolVLM2) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en BF16; checkpoints Lightning de 31.4 GB) |
| Idiomas soportados | ru (según metadatos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (códec), checkpoints Lightning `.ckpt` (VLA) |

## Arquitectura y entrenamiento

El modelo parte de SmolVLM2-2.2B, un modelo visión-lenguaje, y le añade un cabezal de predicción de acciones que opera sobre un códec RVQ (residual vector quantization) congelado. La generación de acciones se organiza en 3 bloques BAR. El ajuste es completo, sin LoRA, en BF16. El seed 0 se entrenó desde cero hasta el paso 10.000 y se detuvo ahí; se conservan checkpoints en los pasos 5.000, 7.000, 9.000 y 10.000.

El entrenamiento se realiza sobre el benchmark CALVIN, en la variante D→D, con datos convertidos de acciones e índices para el códec. No se especifican en la información disponible el número de tokens, la composición del dataset, ni si hubo RLHF o DPO. La innovación técnica destacable es el uso de un códec RVQ congelado para discretizar acciones y la estructura BAR de 3 bloques, junto con un protocolo de evaluación closed-loop HULC (SR1–SR5, AvgLen) y comparaciones bootstrap pareadas.

## Capacidades

- Predicción de acciones robóticas a partir de observaciones visuales e instrucciones en lenguaje natural, en el entorno CALVIN.
- Control de manipulación de un brazo robótico simulado con instrucciones de lenguaje.
- Ejecución de tareas encadenadas en closed-loop (protocolo HULC).
- Codificación y decodificación de acciones mediante códec RVQ.
- Reproducibilidad de experimentos: código de entrenamiento, evaluación, configuraciones y protocolos incluidos.
- Soporte de evaluación estadística con bootstrap pareado y métricas SR-50/300/500.
- No se documentan tool calling, function calling, agentes multi-paso, visión general, audio ni modo thinking.

## Casos de uso

- Reproducción de experimentos VLA: usar el código y las configuraciones para reentrenar el seed 1 con la misma receta que el seed 0, comparando resultados con el protocolo cerrado.
- Investigación en manipulación robótica: emplear el modelo como base para estudiar la discretización de acciones con códecs RVQ en tareas de CALVIN.
- Evaluación comparativa de VLA: utilizar las mediciones SR1–SR5 y AvgLen para contrastar variantes de arquitectura o de códec.
- Desarrollo de pipelines de entrenamiento: reutilizar el código de `third_party/actioncodec` y `calvin_hicora` en proyectos propios de aprendizaje por imitación.
- Estudio de ajuste completo frente a LoRA: el repositorio documenta un ajuste completo en BF16, útil para analizar costes y resultados frente a alternativas parametrizadas eficientemente.
- Auditoría de reproducibilidad: los checksums SHA-256 y los logs de entrenamiento y evaluación permiten verificar la integridad de los artefactos en un entorno de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a `docs/RESULTS_SEED0_RU.md` y a `measurements/` para los resultados del seed 0 (SR1–SR5, AvgLen, SR-50/300/500), pero los valores concretos no se incluyen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; los checkpoints del VLA ocupan 31.4 GB cada uno en BF16, lo que sugiere al menos 32 GB de VRAM para cargar el modelo sin cuantizar.
- GPU recomendadas: no disponible. Por tamaño (2.2B en BF16) cabría en GPUs de 40–80 GB (A100, H100) y, con cuantización, potencialmente en consumer de gama alta; no se confirma en la información.
- ¿Cabe en consumer GPU?: no confirmado; el tamaño del checkpoint (31.4 GB) excede la VRAM de la mayoría de GPUs de consumo sin cuantización.
- Opciones de despliegue: el repositorio usa código propio (`calvin_hicora`, `third_party/actioncodec`) y checkpoints Lightning; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos VLA (por ejemplo, OpenVLA, RT-2 o variantes de SmolVLA) ni datos de rendimiento que permitan una comparativa rigurosa.

## Limitaciones y advertencias

- El repositorio es un conjunto de artefactos de experimento, no un modelo empaquetado para uso directo en producción.
- El modelo está entrenado específicamente para CALVIN D→D; su generalización a otros entornos robóticos no está documentada.
- El idioma declarado es ru; el soporte multilingüe no está confirmado.
- Riesgo de alucinación en la generación de lenguaje no evaluado en la información disponible.
- Sesgos conocidos: no documentados.
- El tamaño del repositorio (126.3 GB) y la descarga por defecto de todos los pesos pueden consumir recursos considerables; se recomienda usar `--include` selectivo.
- Licencia Apache 2.0 permite uso comercial, pero el modelo depende de SmolVLM2-2.2B, cuyas condiciones deben verificarse por separado.
- No se documentan límites de contexto ni restricciones de uso adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/gadzhiaskhabaliev/Calvin-SmolVLA2b
- Dataset CALVIN: https://huggingface.co/datasets/hackhackhack66666/calvin_dataset
- Guía seed 1 (referenciada): `docs/GUIDE_SEED1_RU.md`
- Resultados seed 0 (referenciados): `docs/RESULTS_SEED0_RU.md`
- Código (referenciado): `code/` (rama HiCoRA-VLA)
