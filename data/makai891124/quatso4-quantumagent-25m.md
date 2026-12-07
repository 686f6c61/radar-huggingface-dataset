# makai891124/QuatSO4-QuantumAgent-25M

## Resumen

QuatSO4-QuantumAgent-25M es un modelo de lenguaje de 25,7 millones de parámetros entrenado desde cero por el desarrollador independiente makai891124. Se presenta como un agente de uso de herramientas con auto-evolución en línea, construido sobre un backbone híbrido que combina capas de espacio de estados con recurrencia cuaterniónica no abeliana SO(4), mezcladores ortogonales basados en compuertas de matchgate, canales cuánticos CPTP y atención RoPE dispersa. El modelo está diseñado específicamente para tareas de simulación y verificación de circuitos cuánticos, con un bucle cerrado de razonamiento, llamada a herramientas y verificación numérica.

La propuesta técnica es inusual: en lugar de un transformer convencional, el modelo integra primitivas algebraicas cuánticas directamente en la arquitectura y afirma que sus invariantes están verificados formalmente en Lean 4. El entrenamiento se realizó en una única GPU de consumo (RTX 4070 Ti SUPER, 16 GB), lo que sitúa el proyecto en la categoría de experimento de investigación más que de modelo de producción.

Con solo 25 millones de parámetros y un vocabulario de 8192 tokens (Byte-BPE sin pérdida para inglés y chino), su relevancia actual es limitada para aplicaciones generales, pero resulta interesante como prueba de concepto de arquitecturas híbridas SSM-cuánticas con verificación formal y como banco de pruebas para agentes con herramientas deterministas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 6 capas SO(4) quaternion state-space scan, 2 capas CPTP, 2 capas de atención RoPE dispersa, 8 capas totales; mezcladores Cl(2d) matchgate en bloques FFN |
| Parametros totales | 25.732.200 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en fp32 safetensors) |
| Idiomas soportados | Inglés, chino |
| Licencia | MIT |
| Formato de pesos | safetensors (fp32) |

## Arquitectura y entrenamiento

El backbone tiene 8 capas con dimensión de modelo de 512, tamaño intermedio de 896 y embeddings de palabras atados. Seis capas (0, 1, 2, 4, 5, 6) implementan un escaneo asociativo SO(4) con 128 canales cuaterniónicos (128 x 4 = 512), aplicando una recurrencia bilateral sobre S^3 x S^3 con exponencial cuaterniónica estabilizada por Taylor en fp32 y decodificación con caché O(1). Dos capas (2 y 5) incorporan canales cuánticos CPTP con 64 canales de Bloch de un qubit, con codificación de Bloch puramente imaginaria y contracción de Kraus. Dos capas (3 y 7) usan atención RoPE dispersa con 8 cabezas y rope_theta=10000, de modo que el 75% de las capas son recurrentes O(T).

Los bloques FFN de las seis capas SO(4) incluyen mezcladores ortogonales Cl(2d) matchgate con 4 rotaciones de Givens, que preservan la norma l2 de canal a precisión de máquina. El modelo fue entrenado desde cero, no es un fine-tune ni un LoRA, sobre una única RTX 4070 Ti SUPER de 16 GB. El dataset indicado es wikitext (composición completa no detallada). No se especifican número de tokens de entrenamiento ni si hubo RLHF o DPO. La model card afirma que los invariantes algebraicos están verificados en Lean 4.36.0 (15 teoremas, sin `sorry` ni `native_decide`), incluyendo conservación de norma unitaria, asociatividad del escaneo, gradientes adjuntos exactos, doble cobertura espinorial 4π, ortogonalidad de Givens y separación de orden no abeliano frente a U(1).

## Capacidades

- Generación de texto autoregresiva en inglés y chino.
- Razonamiento estructurado con etiquetas think y un bucle cerrado de pensamiento, llamada a herramienta, resultado y verificación.
- Uso de herramientas (tool calling) mediante un sandbox determinista con seis verificadores de física y álgebra cuántica implementados en NumPy sin dependencias.
- Simulación y verificación de circuitos cuánticos: estados GHZ, códigos de corrección de errores como [[5,1,3]], normas y entropía de entrelazamiento.
- Auto-evolución en línea mediante `evolve_online`, que congela los pesos base y adapta solo el 0,669% de parámetros en el espacio tangente so(4), con rollback atómico ante violación de anclas.
- Capacidades multilingües limitadas a inglés y chino.
- No se documentan capacidades de visión, audio ni matemáticas generales fuera del dominio cuántico.

## Casos de uso

- Verificación de circuitos cuánticos pequeños: el modelo puede simular estados GHZ o códigos de corrección y comprobar norma y entrelazamiento usando las herramientas deterministas, lo que resulta adecuado porque el resultado numérico lo produce el verificador, no el modelo.
- Docencia e investigación en computación cuántica: sirve como entorno reproducible para experimentar con canales CPTP y álgebra SO(4) en un modelo de 25M parámetros que cabe en una GPU de consumo.
- Prueba de concepto de agentes con verificación formal: el bucle pensamiento-herramienta-verificación permite estudiar cómo un modelo pequeño se apoya en ejecución externa para reducir alucinaciones en dominios algebraicos.
- Investigación en arquitecturas híbridas SSM: útil para comparar capas recurrentes cuaterniónicas frente a transformers de tamaño equivalente en tareas de recuperación asociativa.
- Experimentos de adaptación en línea: `evolve_online` permite probar adaptación con muy pocos parámetros (0,669%) y rollback ante degradación, útil en estudios de aprendizaje continuo.
- Generación de texto bilingüe EN/ZH de dominio restringido: puede emplearse en prototipos de asistente técnico especializado en física cuántica, siempre con validación humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,1 GB de pesos más overhead de activaciones y caché; cabe holgadamente en cualquier GPU moderna.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor entrenó en una RTX 4070 Ti SUPER de 16 GB.
- Cabe en GPU de consumo: sí, en GTX 1650, RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requiere código personalizado); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y la presencia de kernels CUDA propios `sm_89` y capas no estándar hace improbable su compatibilidad directa.
- Latencia y throughput: no disponibles. El escaneo SO(4) tiene caché O(1) para decodificación y el 75% de las capas son recurrentes, lo que en teoría favorece la generación larga, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QuatSO4-QuantumAgent-25M | 25,7M | no disponible | Híbrida SSM cuaterniónica + CPTP + atención | MIT | Hugging Face, código custom |
| RoPE-Transformer-25M (baseline citado) | ~26,7M | no disponible | Transformer estándar | no disponible | no disponible como checkpoint público |
| Mamba-130M | 130M | 2048 | SSM selectivo | Apache 2.0 | Hugging Face |
| GPT-2 small | 124M | 1024 | Transformer | MIT | Hugging Face |

La comparación directa es difícil porque el modelo del autor no publica benchmarks ni un transformer de referencia con pesos accesibles. Frente a Mamba o GPT-2 small, QuatSO4 es cinco veces más pequeño y su dominio está restringido a tareas cuánticas verificables.

## Limitaciones y advertencias

- Con 25,7M de parámetros, la capacidad de conocimiento general y de razonamiento abierto es muy limitada; no es adecuado como asistente generalista.
- El vocabulario de 8192 tokens y el entrenamiento sobre wikitext sugieren una cobertura lingüística y de dominio estrecha.
- Riesgo de alucinación alto fuera del bucle con herramientas; la verificación solo cubre las seis herramientas incluidas.
- La model card no documenta sesgos específicos, pero un entrenamiento desde cero en wikitext puede heredar sesgos del corpus.
- Requiere `trust_remote_code=True` y código Python personalizado, lo que implica revisar el código antes de ejecutarlo en producción.
- Los kernels CUDA propios están orientados a `sm_89`; en otras arquitecturas se usa el fallback en PyTorch, con posible pérdida de rendimiento.
- No hay información sobre longitud de contexto máxima, lo que impide planificar conversaciones largas.
- La licencia MIT permite uso comercial, pero la ausencia de benchmarks y de validación externa desaconseja su uso en producción sin evaluación propia.
- El proyecto tiene 0 descargas y 0 likes en el momento de la ficha; no hay evidencia de uso comunitario ni de mantenimiento a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/makai891124/QuatSO4-QuantumAgent-25M
- Repositorio GitHub (código fuente, kernels CUDA, pruebas Lean 4, datos y monografía): https://github.com/makai891124-prog/quat-qft-sim
- Dataset wikitext: https://huggingface.co/datasets/wikitext
