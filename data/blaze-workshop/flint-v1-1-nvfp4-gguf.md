# Blaze-Workshop/Flint-v1.1-NVFP4-GGUF

## Resumen

Flint-v1.1-NVFP4-GGUF es la conversión a formato GGUF del modelo RecursiveSI/flint-v1.1-nvfp4, un transformer de tipo Mixture-of-Experts (MoE) con 39.785 millones de parámetros totales y 2.500 millones activos por token. Lo publica el usuario Blaze-Workshop y está pensado para ejecutarse en hardware modesto, incluyendo portátiles con 4 GB de VRAM o incluso en modo solo CPU, gracias a una cuantización NVFP4 de solo pesos (W4A16) que reduce el peso del modelo de unos 80 GB en BF16 a 22,91 GB.

El modelo base es un MoE de 49 capas con 256 expertos y enrutamiento top-6, más dos capas densas frontales, con una ventana de contexto nativa de 262.144 tokens y un vocabulario de 150.144 entradas. El repo incluye la plantilla de chat oficial (chat_template.jinja) embebida, lo que permite usarlo directamente con llama.cpp mediante la opción --jinja.

Su relevancia actual radica en que demuestra que un MoE de casi 40.000 millones de parámetros puede desplegarse en equipos de consumo con una pérdida de calidad declarada de solo el 1,2 % (98,7 % de retención) frente al modelo de precisión completa en seis suites de agentes de código. El autor reporta velocidades de 26,6 tokens por segundo en una GTX 1650 de 4 GB, lo que lo convierte en una opción práctica para inferencia local en Windows.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | FlintForCausalLM (transformer MoE) |
| Parámetros totales | 39.785.323.896 (39,8 B) |
| Parámetros activos | 2,5 B (MoE top-6 sobre 256 expertos) |
| Longitud de contexto | 262.144 tokens (nativo) |
| Tipos de cuantización | NVFP4 W4A16 (file_type=39), solo pesos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un único archivo Flint-v1.1-NVFP4.gguf, 22.912.367.424 bytes) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos con 49 capas, de las cuales las dos primeras son densas y el resto emplean 256 expertos con enrutamiento top-6. Esto explica la relación entre parámetros totales (39,8 B) y activos (2,5 B): en cada token solo se activa una fracción pequeña de la red, lo que reduce el coste computacional por token a pesar del tamaño del modelo. El vocabulario es de 150.144 tokens y el checkpoint contiene 1.264 tensores.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; la model card no los detalla. La innovación técnica destacable de esta publicación concreta es la cuantización NVFP4 de solo pesos (W4A16), que mantiene las activaciones en 16 bits y comprime los pesos a 4 bits en formato NVFP4, reduciendo el footprint a 21,34 GiB. El autor declara una retención de calidad del 98,7 % (90,8 % frente a 92,0 % de media en seis suites de agentes de código, una diferencia de ~1,2 %). No se mencionan técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en formato chat, con plantilla oficial embebida.
- Razonamiento multi-paso y uso como agente de código, según las suites de evaluación de agentes de código citadas por el autor.
- Soporte de tool calling y function calling a través de la plantilla de chat y de la integración con llama.cpp (--jinja).
- Capacidades multilingües: no disponibles (no se especifican idiomas).
- Contexto largo de hasta 262.144 tokens nativos, útil para documentos extensos y conversaciones multi-turno.
- Compatible con endpoints (tag endpoints_compatible) para servir como API compatible con OpenAI mediante KineT-rex.
- No se declaran capacidades de visión ni de audio.

## Casos de uso

- Asistencia de código en local: el modelo puede generar y revisar código en un portátil con 4 GB de VRAM, integrándose en editores o terminales mediante llama.cpp o KineT-rex, sin depender de la nube.
- Agentes de código autónomos: las suites de evaluación citadas (agentes de código) y el soporte de tool calling lo hacen adecuado para pipelines que encadenan llamadas a herramientas y edición de archivos.
- Servidor local compatible con OpenAI: con `kinetrex serve` se levanta un endpoint compatible que permite conectar aplicaciones existentes sin cambiar el código cliente.
- Procesamiento de documentos largos: la ventana de 262.144 tokens permite resumir o consultar contratos, informes o bases de código extensas en una sola pasada.
- Atención al cliente automatizada: conversaciones multi-turno con contexto largo y plantilla de chat oficial, desplegable en hardware de bajo coste.
- Prototipado e investigación en entornos con recursos limitados: permite experimentar con un MoE de 39,8 B en CPU o en GPU de gama de entrada, algo inviable con el modelo en BF16.
- Inferencia en modo solo CPU: el autor reporta 13,38 tokens por segundo en un tier x86_64 sin GPU discreta, útil para servidores sin acelerador.

## Benchmarks y rendimiento

| Benchmark / métrica | Resultado | Notas |
|---|---|---|
| Retención de calidad vs. base | 98,7 % (90,8 % vs. 92,0 % media) | 6 suites de agentes de código, ~1,2 % de diferencia |
| Live ConPTY 4k ctx | 26,6 t/s | GTX 1650 4 GB, Ryzen 5 5600H, 16 GB DDR4 |
| Live ConPTY 16k ctx | 26,8 t/s | Misma referencia |
| Warm Serve (kinetrex serve) | 24,11–26,70 t/s | Servidor local compatible con OpenAI |
| kinetrex bench | 25,15 t/s | 23,92 t/s (4k) y 23,61 t/s (16k q8) en frío |
| CPU-only tier 1 (x86_64) | 13,38 t/s (74,7 ms/token) | Sin GPU discreta |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF ocupa 21,34 GiB; con offload parcial a GPU y el resto en RAM, cabe en configuraciones con 4 GB de VRAM (el autor lo demuestra en una GTX 1650).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para offload parcial; para carga completa se necesita un acelerador con 24 GB o más (RTX 3090/4090, A100, H100) o bien repartir entre VRAM y RAM del sistema.
- Cabe en GPU de consumo: sí, con offload parcial; el autor lo ejecuta en una GTX 1650 de 4 GB.
- Opciones de despliegue: llama.cpp (llama-cli con --jinja, -ngl 99, -fa on), KineT-rex (Windows, `kinetrex pull flint`, `kinetrex serve`, `kinetrex chat`) y servidores compatibles con OpenAI a través de KineT-rex.
- Latencia y throughput: 26,6–26,8 t/s en GTX 1650 con contexto de 4k y 16k; 24,11–26,70 t/s en servidor local; 13,38 t/s en modo solo CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Flint-v1.1-NVFP4-GGUF | 39,8 B totales / 2,5 B activos | 262.144 | Apache 2.0 | GGUF NVFP4, 22,91 GB |
| RecursiveSI/flint-v1.1-nvfp4 (base) | 39,8 B totales / 2,5 B activos | 262.144 | Apache 2.0 | NVFP4 (no GGUF) |
| RecursiveSI/flint-v1.1 | 39,8 B totales / 2,5 B activos | 262.144 | Apache 2.0 | BF16 (~80 GB) |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada; los únicos términos de comparación disponibles son las variantes del propio modelo base.

## Limitaciones y advertencias

- No se especifican los idiomas soportados; el rendimiento en castellano no está documentado.
- La cuantización NVFP4 introduce una pérdida de calidad declarada de ~1,2 % en suites de agentes de código; el impacto en otras tareas no está medido.
- Riesgo de alucinación inherente a los modelos generativos; no hay evaluación específica publicada.
- Sesgos conocidos: no disponibles.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el archivo LICENSE del repo.
- El rendimiento reportado se ha medido en hardware muy concreto (GTX 1650, Ryzen 5 5600H, Windows 11); los resultados en otras plataformas pueden variar.
- El contexto nativo de 262.144 tokens puede no ser alcanzable en la práctica con 4 GB de VRAM sin offload a RAM, lo que degrada la velocidad.
- No se documentan capacidades de visión ni de audio; no debe asumirse su disponibilidad.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/Blaze-Workshop/Flint-v1.1-NVFP4-GGUF
- Modelo base NVFP4: https://huggingface.co/RecursiveSI/flint-v1.1-nvfp4
- Modelo base completo: https://huggingface.co/RecursiveSI/flint-v1.1
- Web e benchmarks interactivos de KineT-rex: https://kinet-rex.pages.dev/
- Instaladores de Windows (Hugging Face): https://huggingface.co/Blaze-Workshop/KineT-rex
- Documentación, benchmarks e issues: https://github.com/Blaze-Workshop/KineT-rex-Docs
