# mecattaf/Qwen3-0.6B-Bonaire-Prepared

## Resumen

Qwen3-0.6B-Bonaire-Prepared es un artefacto de preparación offline publicado por el usuario mecattaf que empaqueta el checkpoint Qwen3-0.6B en formato GGUF Q8_0 dentro de un contenedor propietario denominado `BONAIRE-PREPARED-WEIGHTS-1`. No se trata de un modelo nuevo ni de un ajuste fino: los pesos, la cuantización y los metadatos del GGUF original de Qwen se preservan byte a byte, y el repositorio se limita a reorganizarlos en ficheros aptos para una futura cadena de herramientas orientada a la GPU Liverpool de la PlayStation 4 original (2013) y al toolchain gfx704 de Bonaire.

El modelo subyacente es Qwen3-0.6B, un transformer denso de 0,6 mil millones de parámetros desarrollado por Alibaba Qwen, con ventana de contexto nativa de 32.768 tokens y licencia Apache-2.0. La relevancia de este repositorio es fundamentalmente de investigación en preservación y portabilidad de pesos: documenta la reconstrucción verificable del GGUF de origen y sirve como material de referencia para experimentos de ejecución en hardware no convencional.

Es importante subrayar que el autor declara explícitamente `inference_supported: false` y `console_qualified: false`: el repositorio no incluye un grafo ejecutable, ni una implementación de tokenizador, ni una plantilla de chat integrada, ni comandos listos para ejecutar inferencia en PS4. Es, por tanto, un artefacto de preparación, no un modelo desplegable.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-0.6B) |
| Parámetros totales | 0,6 mil millones (modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el autor menciona un "16K validation floor" para admisión en runtime) |
| Tipos de cuantización | Q8_0 (bloques publicados preservados; se mencionan además layouts PTQ1_0 y Maple TQ1_0 en la preparación) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (pesos); el código de ingeniería de Bonaire es GPL-3.0 y se mantiene separado |
| Formato de pesos | Contenedor `BONAIRE-PREPARED-WEIGHTS-1` (`weights.bin` + `weights.index.json` + `source.header.bin` + `source.padding.bin`), derivado de GGUF Q8_0 |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-0.6B, un transformer denso de la familia Qwen3. El repositorio no aporta información sobre la composición del dataset de entrenamiento, el número de tokens vistos ni las etapas de alineación (RLHF/DPO) del modelo original; esos datos corresponden a la model card oficial de Qwen y no se reproducen aquí. El autor aclara que este checkpoint "no es un grafo híbrido Qwen3.5", descartando así cualquier interpretación de arquitectura híbrida.

La innovación técnica del repositorio no está en el modelo sino en el formato de empaquetado. La preparación verifica la reconstrucción completa del GGUF original: cada tensor, la cabecera y metadatos originales, los huecos de alineación y el byte final. Los códecs publicados, los valores de tensor y los bits de escala se preservan; la preparación no constituye entrenamiento ni una nueva cuantización. El índice offline `BNR-WEIGHT-IDX-1` registra el layout físico de cada tensor y cualquier acción de importación puntual (convención o fila de cabecera) solo se aplica si está explícitamente vinculada en el índice. El repositorio incluye `manifest.json`, `publication-files.json` y `checksums.json` para encadenar la integridad de todos los ficheros subidos, y `engine-source.json` fija el commit exacto del motor Bonaire y el cierre de herramientas.

## Capacidades

- Preservación verificable de pesos: reconstrucción byte a byte del GGUF Q8_0 original, con verificación criptográfica (SHA256 del fichero fuente: `9465e63a22add5354d9bb4b99e90117043c7124007664907259bd16d043bb031`).
- Empaquetado en formato `BONAIRE-PREPARED-WEIGHTS-1` con índice offline `BNR-WEIGHT-IDX-1`.
- Soporte de layouts de preparación para matrices PTQ1_0 (layout verificado de 64 filas) y Maple TQ1_0 (códec e interleave propios).
- Herramienta de verificación en host de preparación: `python3 packages/prepare_weights.py verify /absolute/path/to/variant`.
- Capacidades del modelo base Qwen3-0.6B (generación de texto, razonamiento, código): heredadas en teoría, pero no ejecutables desde este repositorio tal como se publica.
- Tool calling, agentes, modo thinking, visión o audio: no disponibles en este artefacto; el autor no los documenta y no hay runtime cualificado.
- Multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- Investigación en preservación de pesos: usar el repositorio como caso de estudio de empaquetado reversible y verificación de integridad de un GGUF, comparando hashes y reconstruyendo el fichero original en un host de preparación.
- Desarrollo del motor Bonaire: servir de fixture de entrada para implementar el índice ejecutable `BNR-MODEL-IDX-1`, el grafo ejecutable y la integración de tokenizador y plantilla de chat que el autor declara pendientes.
- Validación de toolchains gráficos: emplear los tensores preparados para probar pipelines de compilación y admisión en el toolchain gfx704 de Bonaire antes de abordar modelos de mayor tamaño.
- Auditoría de cuantización: verificar que los bloques Q8_0 publicados se preservan en orden de origen y que los bits de escala no se alteran durante la preparación, como control de calidad de pipelines de conversión propios.
- Docencia y formación técnica: explicar con un ejemplo real y pequeño (0,6 GB de repositorio) cómo se estructura un GGUF, qué es un hueco de alineación y cómo se encadena la integridad con manifests y checksums.
- Reproducibilidad de artefactos: fijar el commit `23749fefcc72300e3a2ad315e1317431b06b590a` del repositorio fuente de Qwen y el commit del motor Bonaire para reproducir exactamente el mismo estado de pesos en auditorías internas.
- Base para experimentos de inferencia en hardware no convencional: punto de partida para quien quiera construir un runtime que respete las puertas de admisión declaradas (suelo de validación de 16K, KV en FP16, estado recurrente en FP32, límites térmicos y de memoria de la consola).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor declara explícitamente que no existe ninguna afirmación de throughput, comportamiento térmico, ajuste de memoria ni ejecución en la consola original.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para este artefacto, ya que no incluye runtime. Como referencia, el GGUF Q8_0 de origen ocupa 639.446.688 bytes (unos 0,64 GB), por lo que la carga de pesos en memoria sería inferior a 1 GB en esa cuantización.
- GPU recomendadas: no disponibles para este repositorio. El destino declarado es la GPU Liverpool de la PS4 original (2013) mediante el toolchain gfx704 de Bonaire, sin cualificación por consola.
- Compatibilidad con GPU de consumo: no evaluada en la información proporcionada; el autor no aporta pruebas en RTX, A100 ni H100.
- Opciones de despliegue: ninguna soportada por este repositorio (`inference_supported: false`). No se documenta integración con vLLM, llama.cpp, Ollama ni TGI. El único comando documentado es la verificación offline en el host de preparación.
- Latencia y throughput: no disponibles; el autor renuncia expresamente a cualquier afirmación al respecto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Qwen3-0.6B-Bonaire-Prepared | 0,6 B | no disponible | Contenedor Bonaire (desde GGUF Q8_0) | Apache-2.0 | Artefacto de preparación offline, sin inferencia |
| Qwen/Qwen3-0.6B-GGUF | 0,6 B | no disponible en esta ficha | GGUF | Apache-2.0 | Modelo base listo para llama.cpp y derivados |
| Qwen/Qwen3-0.6B | 0,6 B | no disponible en esta ficha | safetensors | Apache-2.0 | Checkpoint original para fine-tuning e inferencia con transformers |

La comparación relevante es con el propio GGUF de origen: este repositorio no añade capacidad de modelo, sino un empaquetado alternativo con verificación de integridad y orientación a un toolchain específico. Frente al checkpoint original en safetensors, pierde la compatibilidad directa con el ecosistema transformers a cambio de una representación orientada a Bonaire.

## Limitaciones y advertencias

- No es ejecutable: `inference_supported: false` y `console_qualified: false`; faltan grafo ejecutable, tokenizador funcional, plantilla de chat, comprobaciones numéricas end-to-end y cualificación por consola.
- Los bytes de tokenizador retenidos no constituyen una implementación de tokenizador.
- El índice offline `BNR-WEIGHT-IDX-1` no sustituye al índice ejecutable `BNR-MODEL-IDX-1`.
- Sin datos de rendimiento: no hay afirmaciones de throughput, térmica, ajuste de memoria ni ejecución en consola, y no deben inferirse.
- Sin benchmarks publicados: no se puede evaluar calidad, sesgos ni alucinación a partir de este repositorio; habría que remitirse a la evaluación oficial de Qwen3-0.6B.
- Idiomas soportados no documentados en esta ficha.
- Licencia: los pesos conservan Apache-2.0 de Qwen, pero el código de ingeniería de Bonaire es GPL-3.0 y se mantiene separado; conviene revisar la interacción de ambas licencias antes de un uso comercial combinado.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que limita la validación por terceros.
- Fechas de creación y actualización (2026-12-04) posteriores a la fecha habitual de referencia; verificar la vigencia del artefacto antes de integrarlo en cualquier pipeline.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mecattaf/Qwen3-0.6B-Bonaire-Prepared
- Modelo base en GGUF (commit fijado): https://huggingface.co/Qwen/Qwen3-0.6B-GGUF/tree/23749fefcc72300e3a2ad315e1317431b06b590a
- Motor Bonaire (código GPL-3.0): https://github.com/mecattaf/bonaire-engine
- Modelo Qwen3-0.6B original: https://huggingface.co/Qwen/Qwen3-0.6B
