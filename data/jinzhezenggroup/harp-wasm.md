# jinzhezenggroup/HARP-WASM

## Resumen

HARP-WASM es un paquete de despliegue en navegador del potencial interatómico de aprendizaje automático (MLIP) HARP v1.0.0, desarrollado por el grupo jinzhezenggroup. El modelo subyacente es una red DPA3-EFH (`se_repflow`) de 18,3 millones de parámetros, ajustada sobre geometrías reactivas y de estados de transición neutras de H/C/N/O (HORM Transition1x) a nivel ωB97X/6-31G(d). El repositorio no contiene pesos en formato estándar de Hugging Face, sino un bundle compilado para ejecución local en el navegador: WebGPU 1.0 (WGSL), WASM multihebra con pthreads y WASM32 de un solo hilo con SIMD128.

La relevancia del proyecto reside en la compilación completa del grafo de cómputo mediante el compilador GenerativeQC (Array API → TensorIR, diferenciación automática inversa y forward-over-reverse → WASM y WebGPU de extensión dinámica). Esto permite calcular energía, fuerzas analíticas conservativas y productos Hessiano-vector analíticos (HVP) íntegramente en el cliente, sin servidor y sin subir moléculas a la nube. Los pesos FP16 se comparten entre los backends de energía/fuerzas y de HVP, de modo que no hay duplicación de almacenamiento.

El caso de uso principal es la química computacional interactiva: optimización de geometrías, optimización de estados de transición con P-RFO y cálculo de vibraciones armónicas a partir de Hessianos exactos de 3N×3N, todo ello dentro del navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DPA3-EFH (`se_repflow`), red de potencial interatómico con representación equivariante |
| Parametros totales | 18,28 millones (18,3M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo atomístico; el coste escala con el número de átomos N) |
| Tipos de cuantizacion | pesos FP16 (`weights-000.bin` – `weights-002.bin`), dequantizados a FP32 en carga |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | LGPL-3.0-or-later |
| Formato de pesos | binarios FP16 propios (`weights-*.bin`), WASM (`harp.wasm`, `harp_mt.wasm`, `harp_hvp.wasm`, `harp_hvp_mt.wasm`), WGSL + planes JSON para WebGPU 1.0 |
| Tamano del repo | 0,1 GB |
| Backends de ejecucion | WebGPU 1.0 WGSL, WASM-MT (pthreads), WASM-ST (SIMD128) con selección fail-closed |
| Verificacion | SHA-256 obligatoria de los artefactos |

## Arquitectura y entrenamiento

El modelo es un MLIP basado en DPA3-EFH con representación `se_repflow`, de 18,3M de parámetros. Se ha ajustado sobre geometrías reactivas y de estados de transición neutras de H/C/N/O procedentes de HORM Transition1x, calculadas a nivel ωB97X/6-31G(d). No se dispone en la información proporcionada de detalles sobre el número de tokens/estructuras de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO (no aplicables a un MLIP).

La innovación técnica destacable es el pipeline de compilación de GenerativeQC: parte de una Array API, genera TensorIR y aplica diferenciación automática en modo inverso (para fuerzas conservativas, F_i = -∂E/∂r_i) y forward-over-reverse (para HVP analíticos, H·v = -(∂F/∂R)·v). El bundle WebGPU incluye 2.766 shaders para energía y fuerzas (con acumulación de energía en doble precisión Dekker y un máximo de 3 storage buffers) y 7.548 shaders con 2.840 dispatches GEMM para HVP. El bundle WASM usa SIMD128 y Eigen para GEMM, con un techo de memoria lineal de 2 GiB. Los Hessianos completos de 3N×3N se ensamblan en 3(N-1) llamadas HVP aprovechando la invariancia traslacional, con degradación automática a diferencias finitas centrales reducidas por simetría si una molécula grande excede los límites de memoria del navegador.

## Capacidades

- Cálculo de energía potencial de un solo punto para sistemas H/C/N/O neutros en estado singlete.
- Fuerzas analíticas conservativas derivadas por diferenciación automática inversa.
- Productos Hessiano-vector analíticos (HVP) por forward-over-reverse, compartiendo los mismos pesos FP16.
- Ensamblaje de Hessianos exactos de 3N×3N en 3(N-1) llamadas HVP.
- Optimización de geometría.
- Optimización de estados de transición mediante P-RFO.
- Cálculo de vibraciones armónicas y frecuencias a partir del Hessiano analítico.
- Ejecución 100% local en navegador con WebGPU 1.0, WASM multihebra y WASM32 SIMD, con selección automática de backend y verificación SHA-256 obligatoria.
- Sin soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Optimización de geometría molecular en el navegador: el modelo calcula energía y fuerzas analíticas conservativas en cada paso, de modo que un usuario puede relajar una estructura H/C/N/O sin instalar software ni enviar datos a un servidor.
- Optimización de estados de transición: el soporte de P-RFO junto con HVP analíticos permite localizar estados de transición de reacciones orgánicas sencillas (H/C/N/O) directamente en el cliente, útil para docencia y prototipado rápido.
- Cálculo de espectros vibracionales: el ensamblaje del Hessiano exacto en 3(N-1) llamadas HVP permite obtener frecuencias armónicas; en H₂O se reporta un error máximo de 0,20 cm⁻¹ frente al oráculo JAX FP32.
- Integración en cuadernos y herramientas web de química computacional: al compilarse a WASM y WebGPU, el modelo puede incrustarse en aplicaciones web interactivas sin backend, lo que reduce la fricción para pruebas exploratorias.
- Validación de pipelines de MLIP: la verificación SHA-256 y la comparación frente a un oráculo JAX FP32 permiten usar el bundle como referencia reproducible en entornos de solo navegador.
- Docencia y demostraciones: la ejecución local con cero subida de moléculas facilita demostraciones en aula o talleres sobre potenciales interatómicos y diferenciación automática.
- Prototipado de flujos de cribado conformacional: para moléculas pequeñas de H/C/N/O, la combinación de optimización de geometría y frecuencias en el navegador permite descartar conformaciones inestables antes de recurrir a cálculos DFT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card sí incluye una tabla de verificación frente al oráculo de diferenciación automática JAX FP32 de HARP v1.0.0:

| Sistema | Tarea | Backend | Precisión frente al oráculo JAX FP32 |
|---|---|---|---|
| KHP (12 átomos, 3-hidroperoxipropanal) | Energía y fuerzas (pesos FP16) | WASM-ST / WASM-MT / WebGPU en Chromium | \|ΔE\| = 5,56×10⁻³ eV; max\|ΔF\| = 1,01×10⁻³ eV/Å; MAE(F) = 2,20×10⁻⁴ eV/Å |
| H₂O (3 átomos) | Hessiano y frecuencias por HVP analítico (6 llamadas) | WASM-ST | asimetría = 1,34×10⁻⁵ eV/Å²; MAE(H) = 7,29×10⁻⁴ eV/Å²; max\|Δν\| = 0,20 cm⁻¹ (1695,5 / 3899,3 / 4032,6 frente a 1695,4 / 3899,1 / 4032,5 cm⁻¹) |
| KHP (12 átomos) | Columnas de HVP analítico | WASM-ST | max\|ΔH\| = 1,91×10⁻³ eV/Å²; MAE(H) = 2,05×10⁻⁴ eV/Å² |

## Requisitos de hardware

- VRAM: no aplica en el sentido habitual; el modelo se ejecuta en navegador. El bundle ocupa 0,1 GB en disco y los pesos FP16 suman 35,0 MB (36,67 MB decimales).
- Memoria del navegador: el backend WASM tiene un techo de memoria lineal de 2 GiB; si una molécula grande lo excede, se activa la degradación a diferencias finitas centrales reducidas por simetría.
- GPU recomendadas: se recomienda WebGPU de escritorio para el mejor rendimiento interactivo; no se especifican modelos concretos de GPU (no disponible).
- GPU de consumo: el bundle está diseñado para ejecutarse en navegadores de escritorio con WebGPU; no se detallan GPUs concretas compatibles (no disponible).
- Opciones de despliegue: WebGPU 1.0 (WGSL), WASM multihebra con pthreads y WASM32 de un solo hilo con SIMD128, con selección automática fail-closed en ese orden. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia del propio proyecto, el oráculo de comparación es la implementación JAX FP32 de HARP v1.0.0 (`jinzhezenggroup/HARP`), frente a la cual se reportan los errores de la tabla de verificación. No se dispone de comparativas con otros MLIP (por ejemplo, MACE, NequIP o SchNet) en la información proporcionada.

## Limitaciones y advertencias

- Dominio validado restringido: solo sistemas H/C/N/O neutros en estado singlete (HORM Transition1x, ωB97X/6-31G(d)). Los sistemas cargados, de capa abierta o con elementos fuera de H/C/N/O quedan fuera del dominio de entrenamiento validado.
- Riesgo de extrapolación: al ser un MLIP ajustado a un dataset concreto, las predicciones fuera de la distribución de entrenamiento (geometrías muy alejadas, especies cargadas, metales) no son fiables.
- Precisión limitada por FP16: los pesos se almacenan en FP16 y se dequantizan a FP32 en carga; los errores reportados frente al oráculo FP32 son del orden de 10⁻³ eV en energía y 10⁻³ eV/Å en fuerzas para KHP.
- Límite de memoria del navegador: el backend WASM tiene un techo de 2 GiB; para moléculas grandes puede requerirse la degradación a diferencias finitas, con menor precisión y mayor coste.
- Dependencia de WebGPU: el mejor rendimiento requiere un navegador con WebGPU 1.0; sin él se recurre a WASM-MT o WASM-ST, con menor rendimiento.
- Licencia LGPL-3.0-or-later: implica obligaciones de copyleft para obras derivadas y distribución de código; debe revisarse antes de uso comercial o de integración en productos propietarios.
- Verificación SHA-256 obligatoria: los artefactos deben verificarse; un fallo de verificación provoca el rechazo de la carga (comportamiento fail-closed).
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, razonamiento, tool calling ni multilingüismo.
- Sin datos de latencia ni throughput publicados: no es posible estimar el rendimiento en producción a partir de la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/jinzhezenggroup/HARP-WASM
- Repositorio HARP: https://github.com/jinzhezenggroup/HARP
- Compilador y runtime web GenerativeQC: https://github.com/jinzhezenggroup/generativeqc
- GenerativeQC Browser Workbench: no disponible como URL directa en la información proporcionada
