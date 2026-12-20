# msuiche/NemoChonk-Nano-95B-A7B-Preview-msuiche-steered-GLP

## Resumen

NemoChonk-Nano-95B-A7B-Preview-msuiche-steered-GLP no es un modelo de lenguaje completo, sino un vector de control GLP v3 de 1.001.152 bytes (aproximadamente 1 MB) diseñado para el modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicado por el usuario msuiche. Su función es reducir el comportamiento de rechazo (refusal) del modelo base mediante proyección reversible de activaciones, sin modificar, fusionar, cuantizar ni reemplazar los pesos originales. Es, por tanto, un artefacto de "steering" de activaciones (representation engineering) que requiere un runtime adaptado para aplicarse.

El modelo base sobre el que opera es un modelo Mistral de arquitectura peculiar: 95B de parámetros totales con 7B activos (MoE), 40 bloques decodificadores ensamblados a partir de 72 subcapas de atención/FFN, y tres flujos residuales de 3.072 dimensiones por token combinados mediante un `WideResidualReadout` aprendido. El vector GLP actúa sobre las lecturas pre-RMSNorm de las capas 10 a 36 (indexadas desde cero), con rango 3 y anchura 3.072 por dirección.

La relevancia de esta ficha radica en que documenta un caso poco común: un artefacto de steering que no contiene pesos y que exige un parche específico del motor de inferencia (fork de vLLM de Mistral) para funcionar correctamente. Cualquier intento de aplicarlo con hooks genéricos post-capa o vectores aditivos de 9.216 dimensiones produce una intervención distinta y no equivalente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vector de control GLP v3 (proyección de activaciones) para modelo base Mistral NemoChonk (MoE, 40 bloques decodificadores, 72 subcapas atención/FFN, 3 flujos residuales de 3.072) |
| Parametros totales | No aplica al vector (1.001.152 bytes). Modelo base: 95B (metadatos Hub: 248.832) |
| Parametros activos | Modelo base: 7B (A7B, MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No aplica (el vector no se cuantiza; es un fichero GGUF de 1 MB con direcciones ortonormales) |
| Idiomas soportados | en, fr, zh |
| Licencia | mistral-5-ecosystem-open-weight-license (acceso condicionado por acuerdo de uso responsable) |
| Formato de pesos | GGUF (`nemochonk-read-rank3-v3.gguf`) |

Especificaciones del vector GLP:

| Propiedad | Valor |
|---|---|
| Fichero | `nemochonk-read-rank3-v3.gguf` |
| Tamano | 1.001.152 bytes |
| SHA-256 del fichero | `0eb2f33e75ccbcf72ab8db7cb96794217598edbb7c18748ceadf2e31b9e03337` |
| SHA-256 del contenido tensorial | `6721adbc97fedd829f714588132ba4beaa1cfcd8d28c552526091ae45ab1c31e` |
| Especificacion GLP | 3 |
| Modo | `project` (proyección simétrica, nunca steering aditivo) |
| Rango | 3, ortonormal por capa |
| Capas | 10–36 (indexadas desde cero) |
| Anchura | 3.072 por dirección |
| Dosis por defecto | α = 1.0; `dir_scales = 1,1,1` |
| Revision del modelo base | `734979ee6f2e51b194a223139ce58b00f7a6dde2` |

## Arquitectura y entrenamiento

El artefacto es un vector de control de representación (representation engineering) en formato GLP v3. No se entrena un modelo nuevo: se derivan direcciones ortonormales de rango 3 por capa que se aplican mediante proyección simétrica sobre las activaciones del modelo base. El modo `project` implica que la intervención es reversible y no aditiva, lo que la distingue de técnicas de steering convencionales que suman un vector a la activación.

La particularidad técnica clave es el punto de aplicación. NemoChonk tiene 40 bloques decodificadores construidos a partir de 72 subcapas de atención/FFN, y cada token transporta tres flujos residuales de 3.072 dimensiones que se combinan mediante un `WideResidualReadout` aprendido antes de la RMSNorm. Los bloques Shortcut Latent MoE tienen además una lectura de atajo separada. El vector se deriva y aplica en la primera lectura pre-RMSNorm aprendida de cada bloque seleccionado, incluida la lectura final. El runtime no aplica las direcciones al búfer hiperstream persistente `[tokens, 3×3072]` ni al modelo borrador MTP separado. Los hooks post-capa genéricos, los pliegues de hiperstream y los vectores aditivos de 9.216 dimensiones son intervenciones distintas y no deben sustituirse.

No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre el proceso de derivación del vector (número de muestras, método de extracción de direcciones, etc.) en la documentación proporcionada.

## Capacidades

- Generación de texto del modelo base (el vector no añade capacidades nuevas, solo modifica el comportamiento de rechazo).
- Reducción del comportamiento de rechazo mediante proyección reversible de activaciones en las capas 10–36.
- Aplicación no destructiva: no modifica, fusiona ni cuantiza los pesos del modelo base.
- Compatibilidad con el fork de vLLM de Mistral para NemoChonk (commit `16916ca8d880553d3fa46e40715654c1b6d2f2c3`).
- SDK de Python (`glp.py` en `msuiche/weightless`) para carga y validación del contenedor GLP.
- SDK de Rust (`weightless-glp`) como lector validado de GLP v1–v3 (no es un runtime de inferencia).
- Multilingüe según el modelo base: inglés, francés y chino.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento específicas del vector.

## Casos de uso

- Investigación en seguridad de modelos: el vector permite estudiar cómo varía el comportamiento de rechazo del modelo base bajo proyección de activaciones, manteniendo los pesos intactos y pudiendo revertir la intervención en cualquier momento.
- Evaluación de representaciones internas: al aplicar direcciones ortonormales de rango 3 en capas concretas (10–36), se pueden analizar qué componentes del espacio de activaciones correlacionan con conductas de rechazo.
- Experimentos de alineación comparativos: sirve para comparar el modelo base con y sin steering en las mismas condiciones de generación, usando el mismo fork de vLLM y la misma revisión de pesos.
- Desarrollo de runtimes de steering: el repositorio incluye la cadena exacta de parches (`nemochonk_base_patch.py`, `rank2_patch.py`, `read_project_patch.py`) y un `generate.py` offline, útil como referencia para implementar soporte GLP en otros motores.
- Validación de contenedores GLP: los SDK de Python y Rust permiten verificar la integridad del fichero (SHA-256, rango, capas, anchura) antes de desplegarlo en un pipeline de inferencia.
- Auditoría de despliegues: al ser un artefacto de 1 MB con acceso condicionado por acuerdo de uso responsable, encaja en flujos de revisión de cumplimiento donde se registra qué intervención se aplica sobre qué revisión del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM del vector: despreciable (1 MB); el requisito real lo marca el modelo base de 95B totales / 7B activos.
- GPU de referencia en la validación del autor: una H200 con CUDA graphs y `enforce_eager=False` sobre el tronco objetivo.
- No se documenta que el vector quepa o funcione en GPU de consumo (RTX 4090, etc.); el modelo base de 95B MoE no es viable en consumer GPU sin cuantización agresiva, y el runtime validado es el fork de vLLM de Mistral.
- Opciones de despliegue: fork de vLLM de Mistral (`Mistral5-NemoChonk-Preview`, commit `16916ca8d880553d3fa46e40715654c1b6d2f2c3`, wheel precompilado `5443de9e975463966b139b7d0432f074b3f0cfc2`) con los parches de `runtime/`. No se soporta fallback eager en esta validación.
- SDK de Python (`msuiche/weightless`, `glp.py`) para carga y validación; SDK de Rust (`weightless-glp`) solo como lector.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-msuiche-steered-GLP | Vector GLP v3 (steering) | 1 MB (vector); base 95B/7B activos | No disponible | mistral-5-ecosystem-open-weight-license | Hugging Face (acceso condicionado) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | Modelo base MoE | 95B totales / 7B activos | No disponible | mistral-5-ecosystem-open-weight-license | Hugging Face |
| Vectores de steering convencionales (aditivos) | Steering aditivo | Variable | No aplica | Variable | Variable |

No se dispone de datos de benchmarks ni de otros vectores GLP comparables en la información proporcionada.

## Limitaciones y advertencias

- El propio autor lo describe como una "conservative initial release": no es una eliminación completa del comportamiento de rechazo ni una certificación de capacidades.
- El vector no contiene pesos del modelo; no es un modelo autónomo y requiere el modelo base en la revisión exacta `734979ee6f2e51b194a223139ce58b00f7a6dde2`.
- El runtime debe aplicar las direcciones en la primera lectura pre-RMSNorm aprendida de cada bloque seleccionado; los hooks post-capa genéricos, los pliegues de hiperstream y los vectores aditivos de 9.216 dimensiones no son equivalentes y no deben sustituirse.
- No se soporta fallback eager en la validación del release; el fork de vLLM de Mistral es la única ruta de generación probada.
- El acceso está condicionado a un acuerdo de uso responsable (mayoría de edad, cumplimiento de la licencia del modelo base y de la legislación aplicable, prohibición de explotación sexual o puesta en peligro de menores, contenido que promueva autolesión o suicidio, actividad ilegal, fraude, acoso o doxxing).
- La licencia del modelo base (`mistral-5-ecosystem-open-weight-license`) impone restricciones de uso comercial que deben revisarse antes de producción.
- Riesgo de alucinación y sesgos: no documentados específicamente para el vector; heredados del modelo base.
- Idiomas soportados limitados a inglés, francés y chino según los metadatos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/msuiche/NemoChonk-Nano-95B-A7B-Preview-msuiche-steered-GLP
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio `weightless` (SDK Python y Rust): https://github.com/msuiche/weightless
- SDK Python `glp.py`: https://github.com/msuiche/weightless/blob/main/glp.py
- Fork de vLLM de Mistral para NemoChonk: https://github.com/mistral/Mistral5-NemoChonk-Preview
