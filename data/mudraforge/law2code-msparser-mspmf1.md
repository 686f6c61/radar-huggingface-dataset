# MudraForge/law2code-msparser-mspmf1

## Resumen

MudraForge NeuSym MuStage (`MudraForge/law2code-msparser-mspmf1`) es un componente de etiquetado de tokens (token-classification) publicado por MudraForge que forma parte de una cadena de compilación normativa neuro-simbólica denominada law2code. El modelo se distribuye en formato ONNX cuantizado en INT8 (aproximadamente 0,2 GB en el repositorio) y se ejecuta tanto en Node mediante `onnxruntime-node` como en navegador mediante `onnxruntime-web`. Segun la model card, forma parte de un pipeline de seis modelos especializados (combo, operand, closed-class, opcodes deónticos, entidades y referencias cruzadas) que transforman legislación en texto plano en particiones de tokens tipadas y, posteriormente, en AST sin pérdida, grafos de reglas y especificaciones en Literate Catala.

Su relevancia radica en que sustituye el enfoque habitual de un modelo neuronal grande de "Stage 2" para interpretar cláusulas por una etapa simbólica determinista, apoyandose en cobertura del 100% de los tokens etiquetados y en hitos de puntuación explícitos. La model card declara cero expresiones regulares en el código simbólico, lo que facilita la audibilidad del pipeline. Es un modelo especializado en inglés jurídico (leyes de tipo "bare act"), orientado a finanzas corporativas y derecho mercantil, con licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal para token-classification exportada a ONNX (arquitectura base no especificada) |
| Parámetros totales | No disponible (pesos INT8: 153,5 MB en seis ficheros ONNX; tamaño de parámetros no indicado) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | INT8 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (INT8) + manifiesto `models_manifest.json` con digests SHA-256 |

## Arquitectura y entrenamiento

El modelo forma parte de un pipeline de múltiples etapas que la model card detalla con precisión. La etapa 0 realiza ingesto de PDF/XML/HTML con WebAssembly (Artifex `mupdf`), sin Python y sin expresiones regulares, usando geometría de spans (tamaño de fuente, coordenadas de caja delimitadora, comprobaciones de rangos CMap/Unicode). La etapa 1A aplica extractores simbólicos deterministas para `MONEY`, `RATE`, `COUNT`, `DATE` y `DURATION`. Las etapas 1B, 1C y 1.5 usan seis modelos ONNX especializados en INT8: `combo_v1_int8.onnx` (32,4 MB, combos estructurales y escalares), `operand_v1_int8.onnx` (33,1 MB, operandos y subhojas de 5 tarjetas), `stage1c_closed_class_int8.onnx` (22,3 MB, verbos de acción y sintaxis de clase cerrada), `op_v1_int8.onnx` (21,9 MB, opcodes deónticos, matemáticos, lógicos y de anulación), `entity_v1_int8.onnx` (21,9 MB, alcance de actores y términos definidos) y `xref_v2_int8.onnx` (21,9 MB, referencias cruzadas legislativas). Posteriormente, un pool diferido y una retícula de testigos resuelven solapamientos, construyen estructuras de operandos de 5 tarjetas y etiquetan hitos de puntuación (`:`, `;`, `(`, `)`, `"`).

La etapa 2 es un compilador determinista sin componente neuronal que produce AST puros USVM 4.0.0 y los baja a grafos de reglas interactivos y a Literate Catala (`.catala_en`). La model card no proporciona detalles sobre datos de entrenamiento, número de tokens, composición del corpus, ni si hubo RLHF o DPO. Tampoco indica el número de parámetros de los modelos ONNX ni los detalles de entrenamiento de cada uno.

## Capacidades

- Etiquetado de tokens (token-classification) sobre texto legal en inglés con cobertura declarada del 100% de tokens etiquetados (0 tokens sin etiquetar) en los casos de referencia.
- Extracción determinista de entidades normativas: importes (`MONEY`), tasas (`RATE`), recuentos (`COUNT`), fechas (`DATE`) y duraciones (`DURATION`).
- Identificación de estructuras deónticas y opcodes lógicos/aritméticos via `op_v1_int8.onnx`.
- Detección de términos definidos, actores (alcance de entidades) y referencias cruzadas legislativas entre secciones.
- Identificación de cláusulas de proviso (`Provided that`) y bloques de definiciones/explicaciones (`Explanation`, `Definitions`) para su aislamiento en tablas simbólicas.
- Resolución de solapamientos mediante pool diferido y retícula de testigos, con aristas de anáfora.
- Soporte de tool calling: no disponible (el modelo es de clasificación de tokens, no de generación).
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad propia; se da en el pipeline circundante.
- Capacidades multilingües: limitadas al inglés.
- Capacidad especial: inferencia en navegador via `onnxruntime-web` y en Node via `onnxruntime-node`, con ejecución local sin Python.

## Casos de uso

- Análisis automatizado de secciones de la Income-tax Act (India) y legislación similar de estructura "bare act": el pipeline puede trocear secciones completas en frames operativos y definiciones con 0 tokens sin etiquetar, permitiendo auditorías legales reproducibles.
- Extracción de obligaciones y prohibiciones deónticas (`shall`, `shall not apply to`): útil en sistemas de compliance que necesitan convertir texto estatutario en reglas formales verificables.
- Generación de especificaciones en Literate Catala a partir de secciones legales: el compilador de la etapa 2 emite `.catala_en` directamente, lo que permite verificar la norma con herramientas formales del ecosistema Catala.
- Construcción de grafos interactivos de reglas para portales de transparencia normativa: los AST USVM 4.0.0 se bajan a grafos que el usuario puede explorar en la demo pública (`law2code` Space).
- Aislamiento de referencias cruzadas externas (`unresolvedExternals[]`): útil para detectar dependencias entre secciones sin necesidad de cargar el estatuto completo, facilitando el trabajo sobre fragmentos legales.
- Procesado en el navegador de ficheros PDF/XML legales: la ejecución vía WebAssembly y ONNX-web permite construir herramientas client-side que no envían legislación a servidores externos.
- Extracción de definiciones y términos operativos (`definitionsSymbolTable`): útil en bases de conocimiento legal que necesitan separar cláusulas operativas de bloques explicativos (Explanation) en un bare act.

## Benchmarks y rendimiento

La model card publica métricas de cobertura y validez del AST sobre dos secciones concretas de la Income-tax Act, 1961. No se han publicado métricas comparativas contra modelos similares (MMLU, F1 de secuencias, etc.).

| Estatuto | Modo | Tokens cubiertos | Sin etiquetar | Frames operativos | Definiciones | XREF externas | AST válido |
|---|---|---:|---:|---:|---:|---:|---|
| Income-tax Act, 1961 — Section 194C (texto íntegro `(1)–(7)` + `Explanation (i)–(iv)`) | Full bare act | 1.134 / 1.134 (100%) | 0 | 11 | 4 | 4 | `true` |
| Income-tax Act, 1961 — Section 194Q (texto íntegro `(1)–(5)` + `Explanation` intermedia) | Cold zero-edit | 426 / 426 (100%) | 0 | No disponible | No disponible | No disponible | No disponible |

No se han publicado resultados de benchmarks de clasificación estándar (por ejemplo, F1 de token-classification sobre corpus de referencia) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Los pesos totales son 153,5 MB en INT8, lo que sugiere un consumo de memoria del orden de cientos de MB, pero la model card no lo cuantifica.
- GPU recomendadas: no especificadas. El despliegue documentado es en CPU vía `onnxruntime-node` o `onnxruntime-web` (Node y navegador).
- Compatibilidad con GPU de consumo: no documentada; por el tamaño de los pesos (INT8, seis modelos de 22–33 MB), es plausible su ejecución en CPU y previsiblemente en cualquier GPU de consumo con runtime ONNX, pero no está confirmado en la ficha.
- Opciones de despliegue: Node con `onnxruntime-node`; navegador con `onnxruntime-web`; pipeline en JavaScript/WebAssembly con ingesta PDF vía Artifex `mupdf` WASM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No hay modelos comparables documentados en la información proporcionada. El pipeline NeuSym MuStage es un sistema neuro-simbólico especializado en legislación "bare act" en inglés, con cobertura declarada del 100% de tokens y compilación a AST/Catala, sin una alternativa equivalente descrita en la ficha.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MudraForge/law2code-msparser-mspmf1 (este modelo, componente del pipeline) | No disponible | No disponible | Cobertura 100% de tokens en 2 secciones de prueba; 0 sin etiquetar | Apache 2.0 | ONNX público en Hugging Face |
| Alternativas de token-classification legal | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Idiomas: restringido a inglés; otras jurisdicciones o idiomas no están soportados.
- Dominio: orientado a bare-act (leyes tipo Income-tax Act) y a finanzas corporativas/derecho mercantil; su aplicabilidad fuera de esos dominios no está verificada.
- Los benchmarks publicados cubren 2 secciones de un mismo estatuto (194C y 194Q, esta última con resultados parciales en la model card). La cobertura del 100% no está demostrada a escala sobre corpus amplios.
- La model card advierte de que los compiladores de `src/compilers/` son consumidores autónomos de USVM 4.0.0 sin dependencia externa, y que el validador oficial de AST, el OKF Linker y el verificador de políticas de 3 puertas se publicarán próximamente en `@mudraforge/statutory`; hasta entonces la validación está limitada.
- La cuantización INT8 afecta a la precisión numérica, y la model card no documenta la degradación por etapa; los resultados declarados corresponden al cómputo end-to-end.
- Se declara `isAuthorizedToDisburse: false` de forma incondicional en el pipeline; cualquier uso orientado a autorizar desembolsos queda fuera de su alcance y debe tratarse como restricción de diseño.
- No hay información sobre sesgos, alucinación ni evaluación en corpus independiente; los resultados sólo proceden del autor.
- Licencia Apache 2.0: permite uso comercial con atribución y avisos, sin garantías.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MudraForge/law2code-msparser-mspmf1
- Demo interactiva (Space): https://huggingface.co/spaces/yamero999/law2code
- Repositorio y paquete `@mudraforge/statutory`: no disponible (anunciado como pendiente de publicación por el autor en la model card)
- Paper, blog y repos adicionales: no disponibles en la información proporcionada.
