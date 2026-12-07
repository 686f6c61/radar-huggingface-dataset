# Lucasgitguy-co/minimind-mermaid-run2-GGUF

## Resumen

MiniMind-3 Mermaid Run 2 GGUF es una colección de pesos cuantizados en formato GGUF del checkpoint de la epoca 3 del modelo Lucasgitguy-co/minimind-mermaid-run2, un ajuste fino de la arquitectura Qwen3 con 63.912.192 parámetros (aproximadamente 64 millones). Lo publica el usuario Lucasgitguy-co y está pensado para ejecutarse en llama.cpp, con la plantilla de chat ChatML de MiniMind-3 embebida en el propio archivo.

El modelo parte de jingyaogong/minimind-3 (licencia Apache-2.0) y ha sido ajustado específicamente para generar diagramas Mermaid. Su interés no es la calidad de producción, sino la experimentación: es un modelo minúsculo (0,2 GB de repositorio) que permite probar flujos completos de conversión a GGUF, cuantización y despliegue local en hardware muy modesto.

La relevancia actual es acotada pero clara para quien investiga modelos pequeños: sirve como banco de pruebas reproducible de un pipeline de cuantización (F16, Q8_0, Q4_K_M) con verificación de equivalencia frente a transformers, y como ejemplo de ajuste fino de dominio sobre una base de 64M parámetros. El propio autor advierte que los diagramas generados suelen ser incorrectos o estar fuera de tema, por lo que debe tratarse como material experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, arquitectura Qwen3 (según model card del autor) |
| Parametros totales | 63.912.192 (aproximadamente 64M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q4_K_M |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); pesos originales en safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3 según la model card del autor, con 63.912.192 parámetros totales. Es un transformer decoder-only de tamaño muy reducido, derivado de jingyaogong/minimind-3, y ajustado sobre un corpus orientado a la generación de diagramas Mermaid. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO.

Los GGUF se generaron desde el checkpoint `ep3/` con `convert_hf_to_gguf.py` de llama.cpp (checkout `1b6935b`). Como el conversor no reconoce el hash del tokenizador, se usó un wrapper (`convert_with_pre.py`) que lo mapea a `gpt-2`, coherente con su pre-tokenizador `ByteLevel` y la regex de GPT-2. Los token ids y la plantilla de chat provienen del PR abierto #1 del repositorio fuente. Las pruebas, realizadas el 2026-11-16 con llama.cpp 1.0.0 (build 12359), confirman que los token ids de tres prompts con formato de chat coinciden con transformers y que la salida greedy del archivo F16 es idéntica a transformers en float32 sobre esos tres prompts (60 tokens cada uno); Q8_0 y Q4_K_M se verificaron en un solo prompt, coincidiendo las primeras líneas con F16 y divergiendo después.

## Capacidades

- Generación de texto conversacional con plantilla de chat ChatML (minimind-3) embebida en el GGUF.
- Generación de código Mermaid para diagramas (flowcharts, secuencias y otros), aunque con calidad irregular según el propio autor.
- Ejecución en llama.cpp con modo chat mediante `--jinja`.
- Capacidad multilingüe limitada al inglés.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documentan modos especiales como thinking, visión o audio.

## Casos de uso

- Pruebas de pipeline de cuantización: permite reproducir el flujo completo de conversión a GGUF (F16, Q8_0, Q4_K_M) y comparar la salida frente a transformers, útil para validar herramientas propias de conversión.
- Experimentación con ajuste fino de dominio en modelos de 64M: sirve como caso de estudio de cómo un corpus específico (Mermaid) afecta a un modelo base pequeño.
- Docencia y formación: su tamaño (42 MB en Q4_K_M) permite demostrar inferencia local en portátiles y equipos sin GPU dedicada.
- Pruebas de integración de llama.cpp en CI: el modelo es lo bastante pequeño para incluirlo en tests automatizados de tokenización y plantillas de chat.
- Generación de borradores de diagramas Mermaid en entornos de prueba, siempre con revisión humana, dado que las salidas suelen ser incorrectas.
- Benchmarking de latencia en hardware modesto: permite medir throughput de llama.cpp en CPU y en GPUs de gama baja con un modelo de huella mínima.
- Verificación de plantillas de chat: útil para comprobar que un servidor compatible con OpenAI endpoints interpreta correctamente la plantilla ChatML embebida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta pruebas de equivalencia cualitativa: coincidencia de token ids en tres prompts, salida greedy idéntica a transformers en float32 para F16 (60 tokens por prompt) y coincidencia parcial para Q8_0 y Q4_K_M en un prompt.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en todas las cuantizaciones (F16 0,128 GB, Q8_0 0,068 GB, Q4_K_M 0,042 GB).
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria libre; no requiere A100 ni H100. Funciona en CPU sin problema.
- Cabe en cualquier GPU de consumo, incluidas integradas, y en Raspberry Pi y equipos similares.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y por extensión entornos compatibles con GGUF como Ollama o LM Studio si aceptan la plantilla embebida.
- Latencia y throughput: no disponibles de forma medida; por el tamaño del modelo se espera latencia de milisegundos por token en CPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| minimind-mermaid-run2-GGUF | 63,9M | no disponible | Apache-2.0 | GGUF | Ajuste de dominio para Mermaid; calidad baja según el autor |
| jingyaogong/minimind-3 | no disponible | no disponible | Apache-2.0 | safetensors | Modelo base del que deriva; propósito general |
| Lucasgitguy-co/minimind-mermaid-run2 | 63,9M | no disponible | Apache-2.0 | safetensors | Checkpoint original sin cuantizar del que se generan los GGUF |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Calidad de generación muy baja: el autor indica explícitamente que los diagramas suelen ser incorrectos o estar fuera de tema, y que en sus pruebas generó gráficos de tarta ante prompts de flowchart y de secuencia.
- Modelo de 64M parámetros: capacidad de razonamiento y conocimiento factual muy limitada; no apto para producción.
- Solo inglés: no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Riesgo elevado de alucinación y de sintaxis Mermaid inválida.
- Longitud de contexto no documentada; no debe asumirse una ventana amplia.
- Sin soporte documentado de tool calling ni de agentes.
- Licencia Apache-2.0 permite uso comercial, pero la calidad del modelo hace desaconsejable ese escenario; deben respetarse los avisos `NOTICE` y `licenses/` del repositorio.
- La cuantización Q8_0 y Q4_K_M solo se verificaron en un prompt, con divergencia respecto a F16 tras las primeras líneas; para resultados fieles al modelo original debe usarse F16.
- El mapeo del tokenizador a `gpt-2` es un workaround del conversor, no una correspondencia oficial; conviene validar token ids antes de usarlo en pipelines propios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/minimind-mermaid-run2-GGUF
- Modelo base (safetensors): https://huggingface.co/Lucasgitguy-co/minimind-mermaid-run2
- Modelo de origen MiniMind-3: https://huggingface.co/jingyaogong/minimind-3
- Herramienta de calibración: https://github.com/Gitguy268/lvw-calibrate
