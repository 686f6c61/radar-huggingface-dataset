# hanzoai/zen7-mini-35b-a3b-GGUF

## Resumen

Zen 7 Mini 35B-A3B (edición Hanzo AI) es una distribución GGUF cuantizada en ternario (`PTQ1_0`, 1,75 bits por peso) del modelo MoE Zen 7 Mini 35B-A3B, publicado por hanzoai a partir del repositorio maestro `zenlm/zen7-mini-35b-a3b-GGUF`. El modelo combina 35.000 millones de parámetros totales con 3.000 millones activos por token, y está empaquetado para su ejecución en hardware de consumo mediante `hanzo-engine`, que aplica ejecución MoE en streaming y descarga a RAM del sistema de la tabla de embeddings por capa (PLE).

La propuesta técnica es relevante porque demuestra que un MoE de 35B puede ejecutarse con perfiles de menos de 8 GB e incluso menos de 4 GB de VRAM (modo streaming), o unos 9,64 GiB en modo residente completo en GPU, gracias a la cuantización ternaria de los expertos enrutados y a la separación de la tabla PLE en un fichero GGUF auxiliar cuantizado a `Q4_0`. La arquitectura declara una longitud máxima de 1.048.576 posiciones en `config.json`, lo que sitúa al modelo en la categoría de contexto largo.

La distribución se publica bajo licencia Apache 2.0 y soporta inglés, chino y multilingüe. Por su tamaño en disco (21,9 GB en total entre los tres ficheros) y su enfoque en despliegue local y agéntico, está orientada a entornos de inferencia en el borde, estaciones de trabajo con GPU de gama media y despliegues con requisitos estrictos de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido (40 capas, 256 expertos enrutados, 8 activos por token, `ple_layer_ids = [2]`) |
| Parametros totales | 35B (20.480.458.752 parámetros según metadatos del Hub) |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.048.576 posiciones (según `config.json`) |
| Tipos de cuantizacion | `PTQ1_0` ternario ({-1, 0, +1} × d, 1,75 bits por peso) en 114 de 123 tensores de expertos enrutados (bloques 1–38); bloques 0, 39 y 40 en `Q4_K` (up/projection) y `Q6_K` (down projection); tabla PLE en `Q4_0` |
| Idiomas soportados | Inglés, chino, multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero principal y tabla PLE) y safetensors (pesos de recurrencia en `extras/`) |

## Arquitectura y entrenamiento

Zen 7 Mini 35B-A3B es un transformer MoE híbrido de 40 capas con 256 expertos enrutados y 8 expertos activos por token. Incluye una tabla de embeddings por capa (PLE, *per-layer embedding*) cuya capa se identifica como `ple_layer_ids = [2]` en `config.json` y como `ple.layers = [1]` en la numeración de bloques base cero del GGUF. Esa tabla se distribuye en un fichero separado (`Zen7-Mini-35B-A3B-PLE-Q4_0.gguf`, 11.520.260.992 bytes) para poder descargarla a la RAM del sistema y liberar VRAM de GPU. El fichero principal (`Zen7-Mini-35B-A3B-PTQ1_0.gguf`, 10.346.116.768 bytes) contiene el modelo de lenguaje en cuantización ternaria. Un tercer fichero, `extras/zen7_loop_weights.safetensors` (24.549.787 bytes), aporta pesos de recurrencia complementarios.

La cuantización combina QAT (cuantización consciente del entrenamiento) y PTQ (cuantización posentrenamiento): los 114 tensores de expertos enrutados de los bloques 1 a 38 se almacenan en formato ternario `PTQ1_0`, mientras que los bloques 0, 39 y 40 conservan precisiones superiores (`Q4_K` para proyecciones up y `Q6_K` para proyecciones down). Esta mezcla preserva la fidelidad de las capas de entrada y salida, que suelen ser más sensibles a la cuantización agresiva. No se proporcionan en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO.

La model card menciona además diagnósticos formales del proyecto (explorador de testigos Satori con diagnósticos `Cl(4,1)` y Cayley–Dickson, y pruebas formales verificadas por máquina), pero no detalla su relación con el proceso de entrenamiento del modelo.

## Capacidades

- Generación de texto conversacional en inglés, chino y multilingüe.
- Razonamiento multi-paso y soporte para agentes, según la orientación de la distribución a flujos agénticos.
- Integración con MCP (Model Context Protocol), indicada en las etiquetas del modelo y coherente con el enfoque de despliegue agéntico.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`) para servir el modelo a través de APIs compatibles.
- Ejecución local en hardware de consumo mediante perfiles de streaming (menos de 8 GB y menos de 4 GB de VRAM) o modo residente completo en GPU (~9,64 GiB).
- Ejecución de MoE en streaming y descarga de PLE a RAM del host mediante `hanzo-engine`.
- Capacidades de tool calling / function calling: no disponible en la información proporcionada (la etiqueta `mcp` sugiere integración con herramientas, pero no se detalla el soporte de function calling nativo).

## Casos de uso

- Asistente local en estaciones de trabajo sin GPU de gran VRAM: con el perfil de streaming de menos de 4 GB, el modelo puede servir conversaciones multi-turno en equipos con GPU de gama media o incluso portátiles, manteniendo el MoE de 35B residente parcialmente en RAM del host.
- Agentes con herramientas mediante MCP: la etiqueta `mcp` y la compatibilidad con endpoints permiten conectar el modelo a servidores MCP para automatizar tareas de desarrollo (lectura de ficheros, consultas a APIs, ejecución de comandos acotados).
- Procesamiento de documentos largos: la ventana declarada de 1.048.576 posiciones permite resumir o consultar contratos, expedientes o bases de código extensas en una sola pasada, siempre que la memoria disponible soporte el contexto efectivo.
- Atención al cliente multilingüe: el soporte de inglés, chino y multilingüe cubre conversaciones en mercados asiáticos y occidentales, y el MoE reduce el coste por token activo en comparación con un modelo denso de 35B.
- Despliegue privado con requisitos de soberanía de datos: al ejecutarse en local con Apache 2.0, el modelo es adecuado para organizaciones que no pueden enviar datos a APIs externas, como entornos sanitarios o legales.
- Generación de código asistida en IDE: la integración con endpoints y el bajo requisito de VRAM en streaming permiten servir el modelo como backend de autocompletado o chat de código en equipos de desarrollo individuales.
- Prototipado de investigación sobre cuantización ternaria: el modelo sirve como referencia reproducible para estudiar el impacto de `PTQ1_0` en un MoE de 35B con QAT, comparando los bloques ternarios (1–38) con los bloques en `Q4_K`/`Q6_K` (0, 39 y 40).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numéricos en la información disponible. La model card enlaza a una página externa de benchmarks (`zenlm.io/benchmarks`) con referencias a HIP-0311 SEI v1.0 y RSI Bench, pero no incluye tablas con valores concretos (MMLU, HumanEval, GSM8K u otros) en el repositorio ni en los metadatos consultados.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 8 GB y menos de 4 GB en perfiles streaming con `hanzo-engine`; aproximadamente 9,64 GiB en modo residente completo en GPU.
- La tabla PLE (`Q4_0`, 11,52 GB en disco) se descarga a RAM del sistema, por lo que se requiere RAM del host suficiente para alojarla además de los pesos del modelo (el repositorio completo ocupa 21,9 GB).
- GPU recomendadas: no se especifican modelos concretos en la información proporcionada. Por los perfiles de VRAM declarados, el modelo encaja en GPU de consumo de gama media y alta (por ejemplo, tarjetas con 8 GB o más para el modo streaming), pero no se confirma compatibilidad con modelos concretos como RTX 4090, A100 o H100.
- Opciones de despliegue: `hanzo-engine` (con `hanzo-engine serve`, tabla PLE separada y puerto configurable); no se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Los únicos datos comparables disponibles son los del propio repositorio maestro (`zenlm/zen7-mini-35b-a3b-GGUF`), del que esta distribución es un fine-tune/derivado, y cuyas diferencias concretas de cuantización o rendimiento no se detallan.

| Modelo | Parametros totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zen 7 Mini 35B-A3B (hanzoai, GGUF PTQ1_0) | 35B | 3B | 1.048.576 | Apache 2.0 | Hugging Face |
| Zen 7 Mini 35B-A3B (zenlm, maestro) | 35B (según descripción) | 3B (según descripción) | no disponible | Apache 2.0 (según el derivado) | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantización ternaria `PTQ1_0` (1,75 bits por peso) en 114 de 123 tensores de expertos introduce una pérdida de precisión potencialmente significativa frente al modelo maestro; no se publican evaluaciones que cuantifiquen esa degradación.
- La tabla PLE debe descargarse y verificarse por separado; un fichero PLE ausente o corrupto impide la ejecución correcta.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, y fue creado y actualizado el mismo día (2027-01-01), por lo que no hay evidencia comunitaria de uso en producción.
- Riesgo de alucinación: no se dispone de evaluaciones de fidelidad ni de tasas de alucinación.
- Sesgos conocidos: no disponible; el modelo declara soporte de inglés, chino y multilingüe, pero no se detalla la cobertura real por idioma.
- La longitud de contexto declarada (1.048.576 posiciones) no implica que el modelo mantenga calidad en contextos tan extensos; no hay benchmarks de recuperación en contexto largo.
- Aunque la licencia es Apache 2.0, la model card remite a un fichero `NOTICE` con atribuciones de terceros que conviene revisar antes de un uso comercial.
- La ejecución depende de `hanzo-engine`, una herramienta propietaria del ecosistema Hanzo; no se confirma compatibilidad con runtimes GGUF estándar como llama.cpp, lo que puede limitar la portabilidad.
- Los diagnósticos formales y las referencias a `Cl(4,1)` y Cayley–Dickson no constituyen una validación empírica del rendimiento del modelo y no deben interpretarse como tales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hanzoai/zen7-mini-35b-a3b-GGUF
- Modelo maestro: https://huggingface.co/zenlm/zen7-mini-35b-a3b-GGUF
- Checksums SHA256: https://huggingface.co/zenlm/zen7-mini-35b-a3b-GGUF/raw/main/SHA256SUMS
- Licencia: https://huggingface.co/zenlm/zen7-mini-35b-a3b-GGUF/raw/main/LICENSE
- Aviso legal y atribuciones: https://huggingface.co/zenlm/zen7-mini-35b-a3b-GGUF/raw/main/NOTICE
- Benchmarks: https://zenlm.io/benchmarks
- Explorador de testigos Satori: https://zenlm.io/witness
- Pruebas formales: https://proofs.hanzo.ai
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- zoo.network: https://zoo.network
