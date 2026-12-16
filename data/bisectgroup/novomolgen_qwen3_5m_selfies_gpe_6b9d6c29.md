# bisectgroup/NovoMolGen_qwen3_5m_selfies_gpe_6b9d6c29

## Resumen

NovoMolGen es un modelo de lenguaje quimico preentrenado de tipo causal (arquitectura Qwen3) especializado en la generacion de moleculas. Lo desarrolla el grupo bisectgroup y se distribuye bajo licencia Apache 2.0 en Hugging Face. Con apenas 5,8 millones de parametros, es un modelo muy compacto disenado para tareas de generacion molecular en representacion SELFIES, un formato de cadena que garantiza moleculas quimicamente validas al decodificar.

El checkpoint `bisectgroup/NovoMolGen_qwen3_5m_selfies_gpe_6b9d6c29` se entrena bajo parametrizacion de actualizacion maxima (muP) con anchura base `d_base = 384`. Para este checkpoint, con `d_model = 192`, el multiplicador de lectura es `logit_mult = 384 / 192 = 2`, un detalle critico que debe aplicarse al muestrear; de lo contrario, la temperatura efectiva de los logits sera incorrecta. Por ello, la model card recomienda cargar el modelo mediante el helper `load_novomolgen`, que instala automaticamente el hook de escalado muP.

Su relevancia actual radica en que demuestra que modelos de lenguaje quimico de escala muy reducida (5M) pueden entrenarse de forma reproducible bajo muP y desplegarse en entornos con recursos minimos, sirviendo como base para experimentos de generacion molecular, filtrado y exploracion de espacio quimico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Qwen3 (text-generation) |
| Parametros totales | 5.823.552 (~5,8 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de lenguaje quimico, no multilingue natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer causal de la familia Qwen3 con `d_model = 192` y 5,8 millones de parametros totales. Se entrena bajo parametrizacion de actualizacion maxima (muP) con anchura base `d_base = 384`, lo que exige aplicar un multiplicador de lectura de `logit_mult = 384 / d_model = 2` sobre los logits en este checkpoint. El entrenamiento se orienta a la generacion de cadenas SELFIES (representacion de moleculas como cadenas de texto), un dominio donde la validez sintactica de la salida es critica.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF o DPO. Tampoco consta informacion sobre innovaciones adicionales como decodificacion especulativa o atencion lineal. El sufijo `gpe` del identificador sugiere un tokenizador de tipo BPE/GPE, aunque no se detalla en la informacion disponible.

## Capacidades

- Generacion de moleculas en representacion SELFIES mediante generacion de texto autoregresiva.
- Modelado de lenguaje quimico: continuacion y muestreo de cadenas SELFIES condicionadas.
- Generacion condicionada por prefijo (dado un prefijo SELFIES, completar la molecula).
- Compatible con `text-generation-inference` y endpoints compatibles con la API de transformers.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no aplicable (dominio quimico, no lenguaje natural).
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Generacion de bibliotecas moleculares virtuales: muestrear cientos o miles de cadenas SELFIES para construir conjuntos de moleculas candidatas en cribado virtual temprano, aprovechando la validez garantizada del formato SELFIES.
- Aumento de datos para quimica computacional: generar moleculas sinteticas para ampliar datasets de entrenamiento de modelos predictivos de propiedades (QSAR, toxicidad, solubilidad).
- Exploracion de espacio quimico condicionada: dado un prefijo SELFIES que codifica un fragmento o andamiaje, completar el resto de la molecula para explorar derivados.
- Prototipado e investigacion de modelos quimicos de bajo coste: servir como linea base reproducible bajo muP para comparar tecnicas de tokenizacion (SELFIES vs SMILES) o de escalado.
- Filtrado y priorizacion en pipelines de descubrimiento: integrar el modelo en un pipeline que genere candidatos y los pase a un oraculo (docking, propiedades ADMET) para seleccionar los mejores.
- Educacion y demostraciones: ejecutar inferencia en CPU o GPU de gama baja para ilustrar generacion molecular con modelos de lenguaje en talleres y cursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (fp32) para un modelo de 5,8 M de parametros; en la practica cabe en cualquier GPU consumer, e incluso en CPU.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090, etc.); tambien funciona en CPU.
- Cabe en consumer GPU: si, en todas las gamas actuales.
- Opciones de despliegue: transformers (con `load_novomolgen` para aplicar el escalado muP), text-generation-inference (el repo es compatible con endpoints), y en general cualquier runtime que cargue safetensors de transformers. No consta soporte especifico para llama.cpp, Ollama o vLLM.
- Latencia y throughput estimados: no disponibles. Dado el tamano, se espera una latencia muy baja (milisegundos por secuencia) en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen qwen3 5M (este) | 5,8 M | no disponible | Apache 2.0 | Hugging Face |
| Alternativas de generacion molecular de escala similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos directamente comparables en la documentacion proporcionada; la comparativa con alternativas concretas queda como no disponible.

## Limitaciones y advertencias

- Escala muy reducida (5,8 M de parametros): la calidad y diversidad de las moleculas generadas sera limitada en comparacion con modelos de mayor tamano.
- Riesgo de alucinacion en el sentido de generar cadenas SELFIES sintacticamente validas pero quimicamente poco interesantes o no deseadas; el formato SELFIES garantiza validez estructural, no utilidad farmacologica.
- **Advertencia critica de muP**: no muestrear directamente con `AutoModelForCausalLM` sin aplicar `logit_mult = 384 / d_model = 2`; de lo contrario la temperatura efectiva de los logits sera incorrecta. Usar siempre `load_novomolgen`.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; revisar obligaciones de la licencia.
- No hay informacion sobre sesgos, composicion del dataset de entrenamiento ni evaluacion de seguridad quimica.
- No se documenta la longitud de contexto soportada, lo que limita el diseno de prompts largos.
- El identificador incluye un hash (`6b9d6c29`) y la fecha de creacion es 2026-12-16, lo que sugiere un checkpoint experimental o de investigacion; no hay senales de mantenimiento activo (0 descargas, 0 likes en el momento de la consulta).

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_5m_selfies_gpe_6b9d6c29
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
