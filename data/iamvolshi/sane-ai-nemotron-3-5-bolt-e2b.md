# iamVOLSHi/sane-ai-nemotron-3.5-bolt-e2b

## Resumen

SANE AI Nemotron 3.5 Bolt E2B (Certified Exact) es una reempaquetación del modelo NVIDIA Nemotron 3.5 Bolt E2B en BF16 desarrollada por iamVOLSHi (VOLSHi, Darren Hall) bajo el marco que denominan State-Addressed Neural Engineering (SANE AI). La propuesta consiste en sustituir el almacenamiento denso de pesos por una representación direccionada por estado: todos los pesos se resuelven desde una única tabla compartida de 16.633 valores BF16 distintos, indexados por el estado que ocupa cada neurona. El resultado es un paquete de 9.6 GB frente a los 10,25 GB del checkpoint BF16 original (un 6,25 % menos) que, según el autor, produce logits bit-idénticos al modelo de partida.

El modelo base es NVIDIA Nemotron 3.5 Bolt E2B, un modelo de generación de texto en inglés con 5.123.178.979 pesos repartidos en 2.011 tensores. La ficha se centra en la variante Certified Exact, publicada en diciembre de 2026, que incluye un registro de procedencia (recibos de validación, hashes de artefactos y revisión adversarial) para demostrar que la reconstrucción es exacta. Es relevante ahora porque plantea una alternativa a la cuantización clásica: en lugar de perder precisión para reducir el tamaño, propone una codificación sin pérdida verificable, aunque con limitaciones importantes de soporte, licencia y portabilidad.

La distribución es únicamente para Linux con GPU NVIDIA, requiere PyTorch con CUDA y transformers, y no carga los pesos del checkpoint original: solo necesita su directorio de configuración y tokenizador. El modo híbrido (el que se presenta como predeterminado) exige una clave de wrapper que no se incluye en el paquete público.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer del modelo base NVIDIA Nemotron 3.5 Bolt E2B, reempaquetado con representación state-addressed (tabla compartida de estados) |
| Parametros totales | 5.123.178.979 pesos (2.011 tensores) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la representación almacenada es BF16 indexado por estado; no se documentan esquemas de cuantización adicionales) |
| Idiomas soportados | inglés (en) |
| Licencia | openmdw-1.1 (etiquetada como "other" en los metadatos de Hugging Face) |
| Formato de pesos | states.bin (estados empaquetados) + table.npy (tabla compartida de 16.633 valores BF16) + manifest.json; no se usan safetensors ni GGUF |

## Arquitectura y entrenamiento

El paquete no entrena un modelo nuevo: reconstruye el checkpoint BF16 de NVIDIA Nemotron 3.5 Bolt E2B (revisión a72c56a del repositorio nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16) sobre una arquitectura state-addressed. Cada peso se resuelve desde una tabla única de 16.633 valores BF16 distintos mediante el estado que mantiene su neurona, de modo que el modelo reconstruido es, según las mediciones del autor, idéntico al original. El repositorio incluye states.bin (9.605.960.706 bytes) con los estados empaquetados de los 2.011 tensores, table.npy con la tabla compartida, manifest.json con forma, desplazamiento, tamaño en bytes, sha256 y procedencia por tensor, y un loader.py independiente que construye el esqueleto desde la configuración y asienta cada capa Linear y Embedding desde los estados del paquete, sin cargar pesos del checkpoint.

La validación se apoya en recibos reproducibles: Gate A certifica 5.123.178.979 de 5.123.178.979 valores asentados exactos en 2.011 de 2.011 tensores con 0 discrepancias; la paridad de logits frente al original es de diferencia exactamente 0.0 en 4 de 4 prompts de prueba en la ruta BF16 equivalente, y las generaciones greedy de 48 tokens coinciden en 4 de 4. El loader.py ofrece tres modos: híbrido (lazy-cache, predeterminado), preload (carga completa) y tile (estado residente pequeño). En un A100, con mediana de 3 ejecuciones, el modo híbrido decodifica a 15,27 tokens/s frente a 15,58 del original (98,0 %), preload a 15,53 frente a 15,51 (100,1 %) y tile a 2,53 frente a 14,42 (17,5 %). La certificación se vincula al commit c93a4e41dc8751f311664ad816003aaa353b9355 con revisión adversarial PASS (Cain delta 11, 9 de diciembre de 2026) y hash sha256 de states.bin db76aa035229241040d18c3f614a43681079c8a06682af050d1b0bc2082a61a0.

## Capacidades

- Generación de texto en inglés con decodificación greedy y muestreada; el primer token registrado fue " France" ante el prompt "The capital of France is".
- Paridad funcional con el modelo base Nemotron 3.5 Bolt E2B en las rutas evaluadas (logits y generaciones idénticos en los prompts de prueba).
- Ejecución en tres modos de carga (híbrido, preload y tile) con la misma salida bit a bit en los modos medidos.
- Integración con el ecosistema transformers y PyTorch/CUDA mediante loader.py y los módulos del directorio sana/.
- Kernel fusionado opcional que requiere Triton.
- Capacidades multimodales (visión y audio) del modelo base: no verificadas; las secciones correspondientes permanecen en carga lazy y no se resolvieron con prompts de texto.
- Soporte de tool calling, function calling, agentes, modo de razonamiento o capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre compresión sin pérdida de pesos: el paquete permite reproducir la reconstrucción exacta de un checkpoint BF16 y auditar los recibos (Gate A, paridad de logits, hashes) para estudiar representaciones direccionadas por estado frente a cuantización con pérdida.
- Verificación de procedencia de artefactos en cadena de suministro de modelos: manifest.json y receipts/ permiten comprobar tensor a tensor que un modelo distribuido corresponde al checkpoint declarado, útil en auditorías de seguridad de modelos.
- Evaluación de costes de almacenamiento en registro de modelos: con 9,6 GB frente a 10,25 GB del BF16 denso, sirve para medir el ahorro de una codificación sin pérdida antes de decidir si compensa la complejidad del loader.
- Despliegue en servidores Linux con GPU NVIDIA para generación de texto en inglés en modo preload, que no requiere clave y alcanza el 100,1 % de la velocidad de decodificación del original en el A100 medido.
- Experimentación con decodificación de estado residente pequeño (modo tile) en entornos con memoria limitada, asumiendo la caída de rendimiento medida (17,5 % de la velocidad del original).
- Reproducción de resultados de paridad en pipelines de CI: los recibos y el loader permiten ejecutar pruebas de regresión que comparen logits y generaciones contra el modelo base en prompts fijos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos de rendimiento son mediciones de velocidad y paridad del autor:

| Metrica | SANE AI (este paquete) | Original BF16 | Ratio |
|---|---|---|---|
| Decodificacion, modo hibrido (lazy-cache) | 15,27 tokens/s | 15,58 tokens/s | 98,0 % |
| Decodificacion, modo preload | 15,53 tokens/s | 15,51 tokens/s | 100,1 % |
| Decodificacion, modo tile | 2,53 tokens/s | 14,42 tokens/s | 17,5 % |
| Diferencia de logits (ruta BF16 equivalente) | 0.0 | referencia | bit-identico |
| Generaciones greedy de 48 tokens | 4 de 4 identicas | referencia | — |
| Tamano en disco | 9.605.993.972 bytes | 10.246.357.958 bytes | 6,25 % menor |

Mediciones realizadas en un A100, mediana de 3 ejecuciones. La fidelidad a traves de loader.py se comprobo en 4 prompts con longitudes de generacion de 12, 12, 12 y 3 tokens (la ultima terminando en EOS).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el paquete ocupa 9,6 GB en disco y el modo preload carga el modelo completo, por lo que se requiere una GPU con memoria suficiente para el modelo BF16 reconstruido (el original BF16 ocupa 10,25 GB en disco).
- GPU recomendadas: NVIDIA A100 (usada en todas las mediciones del autor); no se documentan pruebas en otras GPU.
- Cabe en GPU de consumo: no disponible; no hay mediciones en RTX 4090 u otras GPU consumer.
- Sistema operativo: Linux obligatorio (el loader lee /proc en las rutas híbrida y preload, y NVIDIA lista Linux como sistema soportado para el modelo base).
- Opciones de despliegue: loader.py incluido en el repositorio con modos hybrid, preload y tile; requiere PyTorch con CUDA y transformers; Triton solo para el kernel fusionado opcional. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 15,53 tokens/s en modo preload y 15,27 tokens/s en modo híbrido sobre A100 (mediana de 3); 2,53 tokens/s en modo tile.
- Dependencia externa: se necesita el directorio del checkpoint nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16 en la revisión a72c56a para configuración y tokenizador (los pesos nunca se cargan).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SANE AI Nemotron 3.5 Bolt E2B (este paquete) | 5.123.178.979 | no disponible | Paridad bit a bit con el base en 4 prompts; 15,53 tokens/s en A100 (preload) | openmdw-1.1 | Hugging Face, 0 descargas, 1 like |
| nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16 (modelo base) | 5.123.178.979 | no disponible | Referencia de las mediciones; 15,51 tokens/s en A100 | no disponible en la informacion proporcionada | Hugging Face (repositorio de NVIDIA) |
| Alternativas de cuantizacion del mismo modelo (GGUF, AWQ, GPTQ) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con otros modelos de la misma categoría o tamaño; la única comparación documentada es frente al checkpoint BF16 original de NVIDIA.

## Limitaciones y advertencias

- La paridad está demostrada en 4 prompts con decodificación greedy; la equivalencia de calidad en un conjunto más amplio no se ha medido.
- La paridad multimodal no está verificada: solo se probaron prompts de texto; visión y audio permanecen en carga lazy.
- El modo híbrido, presentado como predeterminado, requiere una clave de wrapper (SANA_WRAPPER_KEY o --wrapper-key-file) que no se incluye en el paquete público; sin ella solo funcionan preload y tile.
- El modo tile reduce la velocidad al 17,5 % del original en el A100 medido.
- Solo funciona en Linux con GPU NVIDIA; no hay soporte documentado para otros sistemas ni para herramientas estándar de despliegue (vLLM, llama.cpp, Ollama, TGI).
- El modelo solo soporta inglés; no hay datos sobre sesgos, riesgo de alucinación ni comportamiento fuera de los prompts de prueba.
- La licencia openmdw-1.1 está etiquetada como "other" en los metadatos; no se detallan en la información disponible las restricciones concretas para uso comercial, que deben consultarse en el enlace de la licencia.
- El repositorio tiene 0 descargas y 1 like, y la certificación procede de una revisión adversarial del propio autor (Cain delta 11); no hay validación independiente documentada.
- La fecha de creación (diciembre de 2026) y la naturaleza del proyecto (reempaquetado de un modelo de NVIDIA con marca propia) aconsejan tratar las afirmaciones de exactitud con cautela hasta disponer de reproducción externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iamVOLSHi/sane-ai-nemotron-3.5-bolt-e2b
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16 (revisión a72c56a)
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
- Recibos y documentación de validación: directorio receipts/ del repositorio (final-report-dec9.md, gate-a-all-tensors.json, abc-arms-dec9.json, hybrid-measure-dec9.json, preload-measure-dec9.json, loader-fidelity-dec9.json, consolidated-dec9.json, box-full-model-corrected.json, first-run-20261209-1045Z/, first-sampled-token.json)
- No se han encontrado otros enlaces (papers, blogs, demos) en la información proporcionada.
