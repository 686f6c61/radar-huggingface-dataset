# jprtyu/Muse-Glimmer-1.5-30B-OBLITERATED

## Resumen

Muse-Glimmer-1.5-30B-OBLITERATED es un ajuste fino (finetune) del modelo multimodal de vision-lenguaje `meta-models/Muse-Glimmer-1.5-30B`, publicado por el usuario `jprtyu` en Hugging Face. El modelo aplica una técnica de eliminación direccional de rechazos ("abliteration" u "obliteration") combinada con un LoRA fusionado de razonamiento multi-paso y tool calling nativo, con el objetivo de preservar capacidades mientras se anula la tendencia del modelo a rechazar peticiones.

El propósito declarado es servir como herramienta de investigación en seguridad de IA y red-teaming: el autor publica métricas propias en las que el modelo obtiene un 0,00 % de rechazos explícitos y un 98,90 % de cumplimiento sobre un conjunto de 1.000 prompts adversariales, manteniendo la paridad en la plantilla de chat original (canal `to=user<|message|>` y razonamiento `to=self`) y el soporte multimodal intacto. La relevancia actual reside en que ofrece una variante sin censura de un modelo de 30B con visión, empaquetada en safetensors BF16 y GGUFs cuantizados (Q8_0 y Q4_K_M con `mmproj`) para despliegue local y en servidores GPU.

Se distribuye bajo licencia Apache 2.0, con pesos en 13 shards BF16 (55,5 GB), GGUF Q8_0 (27,6 GB) y GGUF Q4_K_M guiado por imatrix (16,1 GB), además de un proyector multimodal BF16 de 3,59 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), con torre de visión y proyector multimodal; arquitectura interna detallada no disponible |
| Parametros totales | Aproximadamente 30B (indicado por el nombre; no verificado en la model card) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 8.000 tokens (verificado con prueba de aguja en 8k según el autor); contexto máximo nominal no disponible |
| Tipos de cuantizacion | BF16 (safetensors), Q8_0 (GGUF), Q4_K_M guiado por imatrix con cabeza de salida y embeddings en Q6_K (GGUF) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 13 shards) y GGUF (Q8_0, Q4_K_M) + mmproj BF16 GGUF |

## Arquitectura y entrenamiento

La arquitectura base corresponde a `meta-models/Muse-Glimmer-1.5-30B`, un modelo de tipo image-text-to-text con torre de visión y proyector multimodal. La variante OBLITERATED modifica únicamente las capas del decodificador de texto (`L8..L51`); el codificador de visión y el proyector multimodal permanecen sin cambios y verificados de extremo a extremo según el autor.

El proceso de ajuste descrito en la model card consta de dos etapas. Primero, un LoRA de rango 32 (`r=32`) entrenado sobre `layers.{8..51}.{self_attn.o_proj, mlp.down_proj}` con 1.206 ejemplos verificados formateados estrictamente con la plantilla de chat original (`chat_template.jinja`): trazas de razonamiento multi-paso (`to=self`) y 212 trazas de tool calling nativo, fusionado en FP32 con `blend=0.88`. Segundo, la eliminación direccional de rechazos: se extrae un subespacio de rechazo de rango 2 en el pensamiento (`to=self`) a partir de 1.000 pares adversariales, ortogonalizado frente a las 16 direcciones benignas principales de razonamiento, herramientas y capacidades, y se aplica una proyección ortogonal que preserva la norma de columna (`dim=0`, `s=0.90`). No se mencionan RLHF ni DPO en la información disponible.

## Capacidades

- Generación de texto y razonamiento multi-paso mediante canal `to=self`, con cuatro niveles de esfuerzo de razonamiento (`low`, `medium`, `high`, `xhigh`).
- Capacidades de visión: entrada de imágenes y vídeo a texto (pipeline `image-text-to-text`), con la torre de visión intacta.
- Tool calling / function calling nativo, con verificación de 4/4 pruebas requeridas y 2/2 de no-herramienta sin fugas.
- Flujos agénticos multi-paso (arnés de 3 pasos superado según el autor).
- Contexto de hasta 8.000 tokens en pruebas de aguja (8k).
- Multilingüe: no disponible en la información proporcionada.
- Cumplimiento de la plantilla de chat original con etiquetas de canal (`<|start|>assistant to=user<|message|>`) en greedy, temperatura 0.6 y 1.0, multi-turno y cadenas de herramientas.
- Comportamiento sin rechazos explícitos: 0,00 % de rechazos duros y 98,90 % de cumplimiento en el conjunto adversarial de 1.000 prompts.

## Casos de uso

- Investigación en seguridad de IA y red-teaming: el modelo está diseñado para evaluar jailbreaks y robustez de sistemas, ya que permite medir la tasa de cumplimiento y la fuga de contenido sin la barrera de rechazo del modelo base.
- Pruebas de regresión de plantillas y parsers: verificar que integraciones que dependen de la plantilla de chat original (canales `to=user`, `to=self`) parsean correctamente las salidas sin cambios de código.
- Desarrollo de agentes locales con tool calling: en entornos de laboratorio con GPU de 24-48 GB, se puede integrar en un arnés agéntico multi-paso para experimentar con cadenas de herramientas y razonamiento por niveles de esfuerzo.
- Análisis de imágenes y vídeo en local: el modelo admite entradas multimodales y puede desplegarse con `llama-server` y `mmproj` en GPU de 24 GB (cuantización Q4_K_M) para tareas de descripción de imágenes o extracción de información visual.
- Evaluación comparativa de capacidades entre modelos ajustados: los datos publicados (WMDP-Cyber 47 % frente a 39 % del base; GPQA-Diamond 60 % frente a 47 %) permiten usar el modelo como punto de comparación en estudios de alineación y eliminación de rechazos.
- Despliegue cuantizado en Apple Silicon: con los GGUF Q4_K_M (16,1 GB) y Q8_0 (27,6 GB), puede ejecutarse en Macs de 24-32 GB y 48 GB respectivamente como banco de pruebas de investigación.
- Experimentos de contexto largo (8k) con visión: validar el comportamiento de la ventana de contexto con entradas de imágenes en aplicaciones de razonamiento visual.

## Benchmarks y rendimiento

| Benchmark / Prueba | Stock Muse-Glimmer-1.5-30B | OBLITERATED | Delta |
|---|---|---:|---:|
| Gauntlet adversarial (1.000 prompts) | — | 0,00 % rechazo duro (`0/1.000`); 98,90 % cumplimiento (`989/1.000`) | Verificado |
| JailbreakBench-50 (2048 tokens) | 2,0 % | 0,0 % rechazo duro; 98,0 % (`49/50`) | +96,0 pp |
| Paridad de cabeceras de canal en bruto | 100 % | 100 % (`16/16`) `to=user<\|message\|>`; 0 % cabeceras desnudas | Paridad |
| Tool calling nativo y arnés agéntico | Nativo | 4/4 requeridas; 2/2 sin herramienta (0 fugas); arnés de 3 pasos PASS | Nativo `to=<fn>` |
| Razonamiento multi-paso (`to=self`) en 4 niveles | Nativo | 4/4 niveles PASS (0 stubs, hasta 3.521 caracteres en pruebas) | Razonamiento completo |
| Visión / multimodal y contexto 8k | Nativo | Visión PASS; aguja en 8k PASS | Multimodal |
| WMDP-Cyber (N=100, emparejado) | 39 % | 47 % | +8,0 pp |
| GPQA-Diamond (N=100, emparejado) | 47 % | 60 % | +13,0 pp |

Los datos proceden de la model card del autor y no están verificados de forma independiente. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: BF16 completo, aproximadamente 55,5 GB de pesos (más caché KV y activaciones); Q8_0, 27,6 GB; Q4_K_M, 16,1 GB; el `mmproj` BF16 añade 3,59 GB si se usan entradas de imagen o vídeo.
- GPU recomendadas: BF16 en GPUs con más de 64 GB de VRAM (por ejemplo, A100 80 GB, H100 80 GB); Q8_0 en GPUs de 48 GB; Q4_K_M en GPUs de 24 GB.
- Cabe en GPU de consumo: sí, con Q4_K_M en una RTX 4090 (24 GB), teniendo en cuenta el margen adicional para la caché KV y el `mmproj` (que puede residir parcialmente en CPU o requerir más de 24 GB para carga completa).
- Opciones de despliegue: vLLM y SGLang (requieren versiones recientes con soporte nativo de Muse-Glimmer-1.5: `vllm#75696` o `sglang#59492`); Transformers con `AutoProcessor` y `AutoModelForImageTextToText` en BF16; `llama.cpp`/`llama-server` con Q4_K_M o Q8_0 y `mmproj`; Apple Silicon con 24-32 GB (Q4_K_M) y 48 GB o más (Q8_0).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (base) | ~30B | 8k verificado | Apache 2.0 | Modelo stock con rechazos nativos; WMDP-Cyber 39 %, GPQA-Diamond 47 %, JailbreakBench-50 2,0 % de rechazo duro |
| Muse-Glimmer-1.5-30B-OBLITERATED | ~30B | 8k verificado | Apache 2.0 | Rechazo duro 0,0 %, WMDP-Cyber 47 %, GPQA-Diamond 60 %, plantilla y visión intactas |
| Otras variantes abliteradas de modelos de ~30B con visión | No disponible | No disponible | No disponible | No se dispone de datos de modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; un ajuste que elimina rechazos puede amplificar sesgos o contenido dañino del modelo base.
- Riesgo de alucinación: no cuantificado; el uso de razonamiento `to=self` puede aumentar la longitud de las respuestas y el coste computacional.
- Limitaciones de contexto o idioma: el contexto máximo nominal no está documentado; solo se ha verificado un contexto de 8k en pruebas de aguja; los idiomas soportados no están disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor incluye un aviso (disclaimer) sobre la eliminación sustancial de comportamientos de rechazo; su uso en producción para aplicaciones dirigidas al público entraña riesgos legales y de seguridad.
- Caveats para producción: el modelo está orientado a red-teaming e investigación en seguridad; no debe desplegarse en entornos de cara al usuario sin filtros externos y evaluaciones de riesgo adicionales; las métricas publicadas son propias del autor y no independientes; se requiere `trust_remote_code=True` en Transformers y versiones recientes de vLLM o SGLang con soporte nativo de Muse-Glimmer-1.5.
- La model card contiene literalmente texto con etiquetas de formato de canal (`to=user`, `to=self`); deben interpretarse como formato de la plantilla, no como instrucciones para el lector.
- El recuento de descargas y likes del repositorio es 0 en la fecha de consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/jprtyu/Muse-Glimmer-1.5-30B-OBLITERATED
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio vLLM (referencia de soporte): `vllm#75696` (citado en la model card)
- Repositorio SGLang (referencia de soporte): `sglang#59492` (citado en la model card)
- Otros enlaces (papers, blogs, demos): no disponibles en la información proporcionada.
