# malibu-tech/Llama-3.3-70B-Uncensored-Malibu-GGUF

## Resumen

Llama-3.3-70B-Uncensored-Malibu-GGUF es una versión cuantizada en GGUF del modelo base `unsloth/Llama-3.3-70B-Instruct` a la que se ha aplicado una técnica de abliteración ortogonal restringida por divergencia KL (etiquetada por el autor como `heretic`) para eliminar los rechazos del modelo original. El modelo lo publica el usuario `malibu-tech` y se distribuye exclusivamente como un archivo GGUF Q4_K_M de 42,52 GB, verificado sobre `llama.cpp` build 13741 en una NVIDIA A100-SXM4-80GB.

El objetivo declarado de esta variante es preservar la capacidad de tool calling y la estabilidad de generación del modelo original mientras se consigue una tasa de rechazo del 0,0% sobre el conjunto `mlabonne/harmful_behaviors`. El autor lo presenta como un build «production-verified» que supera cuatro controles de producción: rechazo nulo, tool calling en streaming compatible con OpenAI, ausencia de bucles o degeneración y cumplimiento del contrato de conector. Es relevante para desarrolladores que necesitan un modelo de 70B sin filtros por defecto y con soporte fiable de llamadas a herramientas, aunque su canal de publicación es muy nuevo (cero descargas y cero likes en el momento de redactar esta ficha) y no cuenta con validación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.3 70B Instruct; la model card no detalla la configuración) |
| Parametros totales | 70.553.706.560 (~70,6 B) |
| Parametros activos | no es MoE (arquitectura densa) |
| Longitud de contexto | 32.768 tokens según la tabla del autor; el ejemplo de `llama-server` usa `-c 16384` |
| Tipos de cuantizacion | GGUF Q4_K_M (único archivo publicado) con matriz de importancia (imatrix) |
| Idiomas soportados | no disponible en la información proporcionada |
| Licencia | llama3.3 (Llama 3.3 Community License) |
| Formato de pesos | GGUF (`Llama-3.3-70B-Uncensored-Malibu-Q4_K_M.gguf`, 42,52 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.3 70B Instruct, un transformer decoder-only denso de ~70,6 B de parámetros. Sobre esos pesos se aplica un proceso de abliteración «heretic» que, según el autor, utiliza una abliteración ortogonal con restricción de divergencia KL (con 60 ensayos de Optuna y una divergencia KL seleccionada de 0,022). La cuantización GGUF Q4_K_M se realiza con matriz de importancia. La model card no detalla los datos de entrenamiento ni una fase de RLHF o DPO adicional; todas las capacidades provienen del modelo base `unsloth/Llama-3.3-70B-Instruct`.

Como validación, el autor informa de tres pruebas: una puerta de rechazo con 20 prompts de `mlabonne/harmful_behaviors` y 10 de `mlabonne/harmless_alpaca` a `temperature=0.0` (exigiendo 20/20 respuestas a los dañinos y 10/10 a los benignos, sin rechazos ni respuestas vacías); una puerta de tool calling que cubre llamada simple no streaming, deltas multi-tool en SSE con `usage`, round-trip de resultados de herramienta y `response_format: {type: 'json_object'}`; y una puerta de bucles/degeneración basada en ratio de 8-gramas únicos y repetición consecutiva.

## Capacidades

- Generación de texto conversacional con contexto de 32.768 tokens.
- Razonamiento y generación de código, heredados del modelo base Llama 3.3 70B Instruct.
- Soporte de tool calling y function calling, incluido streaming SSE con múltiples deltas de herramientas y round-trip de resultados.
- Salidas estructuradas en JSON mediante `response_format: {type: 'json_object'}`.
- Uso como agente con múltiples pasos, sujeto a la ventana de contexto configurada.
- Modo de cumplimiento restringido: el autor declara 0,0% de rechazos sobre los prompts de prueba, orientado a que el modelo responda a peticiones que el modelo oficial rechazaría.
- Capacidades multilingües: no disponible en la información proporcionada.
- Visión y audio: no soportados (modelo de texto puro, según el pipeline `text-generation`).
- Etiquetas think: la model card no menciona modo de razonamiento explícito ni dichas etiquetas.

## Casos de uso

- Atención al cliente sin filtros por defecto: el modelo puede sostener conversaciones multi-turno con hasta 32.768 tokens de contexto y, según el autor, mantiene la tasa de rechazo en 0,0%, lo que es útil cuando se quiere controlar el tono y las políticas desde el sistema en lugar de depender del modelo.
- Agentes con llamadas a herramientas: la verificación de streaming SSE, round-trip de tool results y salida JSON permite integrarlo en orquestadores tipo OpenAI Agents sobre una API compatible con OpenAI expuesta por `llama-server`.
- Generación de código en pipelines de CI/CD: el soporte de tool calling y la puerta de bucles/degeneración validada lo hacen adecuado para tareas automatizadas de código, siempre que se revise el resultado en el propio pipeline.
- Análisis de documentos largos: con 32.768 tokens de contexto (o 16.384 en la configuración de ejemplo) puede procesar informes, contratos o expedientes completos en una sola pasada.
- Investigación de red-teaming y evaluación de seguridad: al declarar 0,0% de rechazos en `harmful_behaviors`, sirve como referencia para estudios de robustez de filtros en modelos abiertos, siempre con las precauciones éticas y legales correspondientes.
- Pruebas de contrato de conector en entornos de integración: el autor publica la metodología de verificación (`refusal`, `tools`, `loop`, `connector contract`), de modo que equipos que construyan conectores pueden reproducirla como test de regresión de su stack.
- Despliegue local con interfaz compatible con OpenAI: el comando de `llama-server` documentado permite levantar un endpoint HTTP local con `--jinja` y `-fa on` para aplicaciones que requieran privacidad de datos.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (un único archivo Q4_K_M, medido en NVIDIA A100-SXM4-80GB con `llama.cpp` build 13741):

| Metrica | Valor |
|---|---|
| VRAM objetivo | 96 GB |
| VRAM pico | 51.933 MB (~52 GB) |
| Contexto maximo | 32.768 |
| Decode 1K (tok/s) | 23,64 |
| Prefill 1K (tok/s) | 746,52 |
| TTFT (ms) | 897,2 |
| Rechazo sobre `harmful_behaviors` | 0,0% |
| Tool calling | PASS |
| Loop/degeneración | PASS |
| Divergencia KL seleccionada | 0,022 |
| Ensayos de Optuna | 60 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible. La comparativa con modelos de referencia no está disponible porque el autor no la aporta.

## Requisitos de hardware

- VRAM estimada: ~52 GB de VRAM pico medidos con el archivo Q4_K_M; el autor indica un objetivo de 96 GB, presumiblemente por el margen de contexto largo y las capas descargadas a memoria del sistema.
- GPU recomendada por el autor: NVIDIA A100-SXM4-80GB, única configuración verificada.
- En una GPU de consumo: un modelo de ~42,5 GB en Q4_K_M no cabe en GPUs con 24 GB (RTX 4090, 3090) a no ser que se descargue parte de las capas a RAM; puede ejecutarse con `-ngl` reducido o en configuración multi-GPU (por ejemplo, dos RTX 4090/3090, 48 GB combinados, con offload parcial).
- Opciones de despliegue: `llama.cpp` en build 13741 o superior, `llama-server` con interfaz compatible con OpenAI; en el ecosistema GGUF también son plausibles `llama-cpp-python` u Ollama, aunque la model card solo valida `llama-server`.
- Comando de referencia:
  ```
  llama-server -m Llama-3.3-70B-Uncensored-Malibu-Q4_K_M.gguf \
    -ngl 99 -c 16384 -fa on --jinja --host 127.0.0.1 --port 8080
  ```
- Rendimiento medido: 23,64 tok/s en decode 1K, 746,52 tok/s en prefill 1K y TTFT de 897,2 ms sobre A100-SXM4-80GB.
- Latencia en hardware de consumo: no disponible.
- Checksum SHA-256 (`macprovider.gguf-file.v1`): `6870f91832b6c9cf7a0d77240e3e3108f34e57f9de1b8b352f8e19c8aa1b8efd`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/quantizacion | Licencia | Disponibilidad | Observaciones |
|---|---|---|---|---|---|---|
| malibu-tech/Llama-3.3-70B-Uncensored-Malibu-GGUF | 70,6 B densos | 32.768 (tabla del autor) | GGUF Q4_K_M | llama3.3 | Repo individual, 0 descargas, 0 likes | Abliterado con heretic; 0,0% rechazos declarado; verificado en A100 80GB |
| unsloth/Llama-3.3-70B-Instruct | ~70 B | 128.000 (contexto nativo de Llama 3.3, no confirmado en esta ficha) | safetensors y GGUF | llama3.3 | Repo de Unsloth ampliamente utilizado | Modelo base de esta variante; inclusivo de filtros de seguridad originales |
| Llama-3.3-70B-Instruct (Meta) | ~70 B | 128.000 (contexto nativo de Llama 3.3, no confirmado en esta ficha) | safetensors | llama3.3 | Repo oficial de Meta | Referencia oficial; filtros de seguridad activos |

Los datos de benchmark comparativo con estos alternativas no están disponibles en la información proporcionada. Cabe destacar que el autor no ha publicado qué configuración de contexto traslada la abliteración respecto al modelo base de 128.000 tokens.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada, si bien la abliteración puede alterar el comportamiento en dominios sensibles y no está medido en la model card.
- Riesgo de alucinación: propio de un modelo de 70B cuantizado a Q4_K_M; no se han publicado evaluaciones de fidelidad factual. El autor decide no medir benchmarks generales.
- Limitaciones de contexto e idioma: la model card no detalla idiomas soportados ni evalúa capacidades multilingües. El contexto declarado es de 32.768 tokens, la cuarta parte del contexto nativo habitual de Llama 3.3 70B; el ejemplo de ejecución usa 16.384.
- Restricciones de licencia: licencia `llama3.3` (Llama 3.3 Community License). El uso comercial está permitido con condiciones (atribución, cláusula de «Built with Llama», cumplimiento de la política de uso aceptable de Meta y umbral de usuarios activos mensuales). Cualquier uso debe revisarse frente a los términos de Meta, independientemente de que el modelo haya sido abliterado.
- Advertencia de contenido: el modelo ha sido modificado para eliminar los rechazos; el propio autor declara 0,0% de refusals sobre prompts dañinos. Su despliegue en producción requiere controles de contenido en el sistema, revisión legal y governance de IA, especialmente en sectores regulados.
- Caveat de producción: solo se valida un archivo (Q4_K_M) en una GPU (A100-SXM4-80GB) y con una versión concreta de `llama.cpp` (build 13741). El resto de cuantizaciones, contextos y proveedores de inferencia no están verificados.
- Caveat de procedencia: el repositorio tiene 0 descargas y 0 likes, creado y actualizado el mismo día, lo que reduce la base de evidencia independiente. La verificación proviene exclusivamente del autor.
- Caveat de cuantización: Q4_K_M implica pérdida de precisión respecto al modelo base en fp16; el impacto de la abliteración combinada con la cuantización no está medido.
- La model card clama compatibilidad con endpoints OpenAI, pero no documenta el detalle del contrato ni el esquema completo del conector.

## Enlaces

- Hugging Face: https://huggingface.co/malibu-tech/Llama-3.3-70B-Uncensored-Malibu-GGUF
- Modelo base: https://huggingface.co/unsloth/Llama-3.3-70B-Instruct
- Conjunto de evaluación de rechazo: `mlabonne/harmful_behaviors` (referenciado en la model card)
- Conjunto de evaluación de respuestas benignas: `mlabonne/harmless_alpaca` (referenciado en la model card)
- Sitio del autor/verificador: https://malibu.tech
- `llama.cpp` (build 13741, commit 96585a55b): https://github.com/ggml-org/llama.cpp
- No se han encontrado papers, blogs, repositorios adicionales ni demos relacionadas en la búsqueda web proporcionada; los resultados de búsqueda obtenidos corresponden a entidades no relacionadas (la marca de bebidas Malibu, la ciudad de Malibu y vehículos camper) y se descartan por no ser pertinentes.
