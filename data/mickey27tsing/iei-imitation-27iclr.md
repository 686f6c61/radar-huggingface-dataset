# Mickey27tsing/iei-imitation-27iclr

## Resumen

El repositorio `Mickey27tsing/iei-imitation-27iclr` agrupa un conjunto de pesos de políticas de imitación para manipulación robótica, entrenadas sobre cuatro tareas de tipo "grasp-and-lift" (agarre y elevación) con objetos denominados `apple`, `duck`, `bank` (hucha) y `trumph` (trofeo, con la grafía original del experimento). Lo publica el usuario Mickey27tsing bajo el paraguas de un trabajo etiquetado como "27ICLR", presumiblemente material asociado a una publicación, y combina tres familias de políticas: ACT, Diffusion Policy y π0.5 (OpenPI).

No se trata de un modelo de lenguaje ni de un modelo fundacional de propósito general, sino de un archivo de pesos de robótica: exportaciones TorchScript congeladas, state-dicts en Safetensors y parámetros π0.5 en BF16 comprimidos como arrays NumPy. El repositorio ocupa 32 GB y no declara licencia ni idiomas soportados, lo que condiciona su uso comercial.

Su relevancia es acotada y experimental: sirve como referencia reproducible para quien quiera cargar políticas de imitación multi-tarea y comparar ACT frente a Diffusion Policy y π0.5 en un mismo conjunto de tareas. No hay métricas de rendimiento publicadas ni afirmaciones de éxito en robot real; el propio autor indica que el archivo excluye grabaciones, calibración y servicios de ejecución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (transformer con acción chunking), Diffusion Policy (difusión sobre acciones) y π0.5 (OpenPI, VLA con una vista RGB) |
| Parametros totales | no disponible (no se declara recuento por checkpoint) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto textual; π0.5 usa horizonte de acción de 50 pasos) |
| Tipos de cuantizacion | BF16 en los parámetros π0.5; TorchScript y Safetensors sin cuantización declarada |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas declaradas) |
| Licencia | no disponible |
| Formato de pesos | TorchScript (`policy.pt`), Safetensors (state-dicts) y arrays NumPy BF16 comprimidos con gzip (π0.5) |

## Arquitectura y entrenamiento

El repositorio contiene tres familias de políticas de imitación entrenadas sobre demostraciones para cuatro tareas de manipulación. ACT se exporta a TorchScript a 15 Hz con un estado robótico de 19 dimensiones; una de las exportaciones (duck) requiere además observaciones de captura de movimiento. Diffusion Policy se exporta también a TorchScript a 15 Hz, con entrada explícita de ruido, y los state-dicts incluyen tanto los pesos del modelo como los de EMA. π0.5 (OpenPI) usa una única vista RGB, estado de 19 dimensiones, horizonte de acción de 50 pasos, frecuencia de entrenamiento de 20 Hz y acciones rellenadas a anchura 32.

No se especifican en la información disponible el número de demostraciones, la composición del dataset, el número de tokens de entrenamiento (no aplica en el sentido de LLM) ni si hubo etapas de RLHF o DPO. Los checkpoints están etiquetados por paso de entrenamiento: ACT multi-tarea a 45.500, trofeo a 46.000 y duck con mocap a 50.000; Diffusion Policy multi-tarea a 20.000, y por objeto a 2.000, 20.000 y 50.000; π0.5 multi-tarea a 250, 6.000 y 10.000, más un delta solo para trofeo a 5.000.

## Capacidades

- Control de manipulación robótica para cuatro tareas de agarre y elevación: `apple`, `duck`, `bank` y `trumph`.
- Políticas multi-tarea que cubren los cuatro objetos con un único checkpoint (ACT, Diffusion Policy y π0.5).
- Políticas específicas por objeto y por paso de entrenamiento para experimentación comparativa.
- Exportaciones TorchScript congeladas con `policy.json` que describe formas de entrada, IDs de tarea soportados y disposición de salida.
- State-dicts en Safetensors para reanudar arquitectura IEI (sin estado de optimizador, generador aleatorio ni iterador de datos).
- Parámetros π0.5 en BF16 con árbol de parámetros anidado descrito en `bf16/manifest.json`, `policy.json`, `model_config.json` y `norm_stats.json`.
- No se declaran capacidades de tool calling, agentes, multilingüismo, visión general, audio ni modo de razonamiento.

## Casos de uso

- Reproducción de experimentos de imitación: cargar las exportaciones TorchScript de ACT o Diffusion Policy con `torch.jit.load` y el `policy.json` correspondiente para replicar las condiciones de los checkpoints publicados.
- Comparación ACT frente a Diffusion Policy: al compartir tareas y estado de 19 dimensiones, permite medir diferencias de comportamiento entre ambas familias bajo el mismo conjunto de objetos.
- Evaluación de π0.5 en robótica de manipulación: los checkpoints multi-tarea a 250, 6.000 y 10.000 pasos permiten estudiar la evolución del aprendizaje con la arquitectura OpenPI y su preprocesamiento.
- Estudio de políticas multi-tarea frente a específicas: el repositorio ofrece ambas variantes (multi-tarea y por objeto) para analizar transferencia entre tareas de agarre.
- Integración en pipelines de investigación con TorchScript: al ser exportaciones congeladas y con metadatos de entrada/salida, se pueden insertar en bucles de control a 15 Hz sin necesidad del código de entrenamiento.
- Análisis de robustez con captura de movimiento: la exportación duck de ACT incorpora observaciones mocap, útil para estudiar políticas que dependen de estado externo adicional.
- Reutilización de pesos para fine-tuning: los state-dicts en Safetensors permiten inicializar la arquitectura IEI en nuevos entrenamientos (sin reanudar el run original, según el autor).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que no se hace ninguna afirmación de rendimiento en robot real para las copias subidas.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamaño del repositorio es de 32 GB, pero incluye múltiples checkpoints y formatos; la huella de un único modelo no se declara.
- GPU recomendadas: no disponible. Al ser políticas de robótica de tamaño moderado y exportaciones TorchScript, es plausible ejecutarlas en GPU de consumo, pero no hay dato confirmado.
- ¿Cabe en GPU de consumo? No confirmado en la información disponible.
- Opciones de despliegue: `torch.jit.load` para TorchScript, `safetensors.torch.load_file` para state-dicts y carga de arrays NumPy BF16 para π0.5 con la arquitectura OpenPI correspondiente. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles. Solo se declaran frecuencias de entrenamiento (15 Hz en ACT y Diffusion Policy, 20 Hz en π0.5).

## Comparativa con modelos similares

| Modelo | Familia | Tareas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| iei-imitation-27iclr (este) | ACT, Diffusion Policy, π0.5 | 4 tareas de agarre | TorchScript, Safetensors, NumPy BF16 | no disponible | Hugging Face (0 descargas) |
| ACT original (Zhao et al.) | ACT | Manipulación ALOHA | PyTorch | MIT (según repo original) | GitHub / paper |
| Diffusion Policy original (Chi et al.) | Diffusion Policy | Manipulación diversa | PyTorch | MIT (según repo original) | GitHub / paper |
| OpenPI π0.5 | VLA | Manipulación general | JAX/PyTorch | no confirmada aquí | OpenPI |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Sin licencia declarada: no se puede asumir uso comercial permitido; conviene contactar con el autor antes de cualquier despliegue productivo.
- Sin métricas de rendimiento ni afirmaciones de éxito en robot real; el autor lo indica explícitamente.
- El repositorio excluye grabaciones, calibración del robot, servicios de ejecución y programas de control, por lo que no es directamente desplegable sin reconstruir ese entorno.
- La carpeta `trumph-5000/xor-delta` de π0.5 contiene solo un delta XOR sin la base BF16 original; no debe sustituirse por un checkpoint multi-tarea.
- Los state-dicts no incluyen estado de optimizador, generador aleatorio ni iterador de datos: no permiten reanudar un entrenamiento exacto.
- Las exportaciones TorchScript dependen de los metadatos de `policy.json` de cada carpeta; usar los de otra exportación puede producir errores de forma.
- La exportación duck de ACT requiere observaciones de captura de movimiento, lo que limita su uso a entornos con ese sensor.
- Riesgo de sobreajuste a las cuatro tareas y objetos concretos; no hay evidencia de generalización a otros objetos o escenas.
- Sin información sobre sesgos, alucinación o comportamiento fuera de distribución; al ser un modelo de control, los fallos se manifiestan como acciones incorrectas, no como texto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Mickey27tsing/iei-imitation-27iclr
- Carpeta TorchScript ACT: https://huggingface.co/Mickey27tsing/iei-imitation-27iclr/tree/main/torchscript/act
- Carpeta TorchScript Diffusion Policy: https://huggingface.co/Mickey27tsing/iei-imitation-27iclr/tree/main/torchscript/diffusion-policy
- Carpeta state-dicts: https://huggingface.co/Mickey27tsing/iei-imitation-27iclr/tree/main/state-dicts
- Carpeta π0.5: https://huggingface.co/Mickey27tsing/iei-imitation-27iclr/tree/main/pi05
