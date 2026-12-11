# MishraJi1204/signoff-4b-sft

## Resumen

Signoff-4B es una familia de modelos de 4.000 millones de parámetros obtenidos por ajuste fino supervisado (SFT) y DPO a partir de `Qwen/Qwen3.5-4B`, especializados en depuración, reparación y linting estricto de código RTL en Verilog-2001 y SystemVerilog. Lo desarrolla Srajan Mishra (`MishraJi1204`) en el marco de la Adaptive Intelligence Challenge y su objetivo es funcionar como asistente local de depuración RTL en entornos air-gapped (sin conexión), ejecutable en hardware de consumo mediante Ollama o `llama.cpp`.

La variante documentada en esta ficha es `signoff-4b-sft`, la primera etapa SFT (v1) de la familia, que conserva el modo de razonamiento nativo con etiquetas think del modelo base. El modelo se evalúa de extremo a extremo contra `iverilog -g2001 -Wall`, `vvp` y arneses NVIDIA CVDP dockerizados, lo que permite medir no solo la corrección funcional sino también la compilabilidad del código generado.

Su relevancia radica en que demuestra que un modelo de 4B puede acercarse al rendimiento de un profesor de 397B en tareas de reparación de un solo fichero RTL (88,33% frente a 96,67% en Signoff-Bench-60), manteniendo un tamaño de aproximadamente 2,7 GB en cuantización Q4_K_M. La licencia es Apache-2.0 y el modelo base es Qwen3.5-4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5-4B); detalles de atención y capas no disponibles |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con Q4_K_M (~2,7 GB) y Q8_0 (~4,3 GB); otros formatos no disponibles |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-4B`, un transformer decoder-only del que la model card no detalla número de capas, dimensión oculta ni mecanismo de atención. Sobre esa base se aplica un ajuste fino supervisado (SFT v1) orientado a diagnóstico y reparación de RTL, conservando el modo de razonamiento nativo con etiquetas think del modelo original. La familia incluye además una variante DPO con verificación por compilador y una variante v2-SFT de respuesta directa que suprime el razonamiento nativo.

Los corpus de entrenamiento se filtraron mediante comprobaciones estrictas de compilación con `iverilog -Wall` y se auditaron contra las 251 tareas de evaluación (Signoff-Bench-60, VerilogEval-v2 y CVDP cid016) mediante hashing SHA-256 normalizado y solapamiento de 12-gramas (se purgaron coincidencias con 8 o más 12-gramas). Tras la limpieza se retuvieron 79.257 filas de `v3_golden_sft_strict2001.jsonl`, 86.569 de `v3_golden_sft_sv2012.jsonl` y 13.993 de `v3_golden_dpo_strict.jsonl`, sin coincidencias exactas SHA-256 y con 1 y 16 solapamientos purgados en los dos primeros corpus respectivamente.

## Capacidades

- Generación de código Verilog-2001 y SystemVerilog con foco en corrección sintáctica y compilabilidad bajo `iverilog -Wall`.
- Diagnóstico de bugs en módulos RTL de un solo fichero, con explicación del fallo y propuesta de reparación.
- Síntesis de especificación a RTL (spec-to-RTL).
- Linting estricto orientado a signoff, con énfasis en eliminar warnings de `-Wall`.
- Razonamiento nativo en modo think, con ganancia medible frente al modo directo (60,26% frente a 48,08% en VerilogEval-v2).
- Edición de repositorios multifichero en formato JSON patch, aunque con rendimiento limitado a esta escala (22,86% en CVDP cid016).
- Ejecución completamente offline en hardware de consumo mediante Ollama o `llama.cpp`.
- No se documentan capacidades de tool calling, function calling, agentes autónomos, visión, audio ni multilingüismo más allá del inglés.

## Casos de uso

- Depuración de módulos RTL de un solo fichero: el modelo diagnostica el fallo y propone un parche que se valida automáticamente con `iverilog -g2001 -Wall` y `vvp`; su 88,33% de Pass@1 en Signoff-Bench-60 lo hace adecuado como primera línea de revisión antes de la intervención humana.
- Linting de signoff en pipelines de CI: integrado como paso previo a la compilación estricta, puede señalar construcciones que generan warnings de `-Wall` y proponer correcciones, reduciendo iteraciones manuales.
- Síntesis de especificación a RTL: a partir de una descripción funcional en lenguaje natural genera un módulo Verilog inicial que el ingeniero refina; útil para prototipado rápido de bloques pequeños.
- Asistencia en entornos air-gapped: al ejecutarse en local con Ollama sobre unos 2,7 GB en Q4_K_M, encaja en estaciones de trabajo de diseño sin acceso a la nube, requisito habitual en flujos VLSI con propiedad intelectual sensible.
- Formación y onboarding de ingenieros RTL: sirve como tutor local que explica errores comunes de Verilog-2001 y SystemVerilog y muestra la corrección compilable, sin enviar código del alumno a servicios externos.
- Reparación de parches multifichero en formato JSON: la variante v2-SFT alcanza un 28,57% en CVDP cid016, por lo que puede emplearse como generador de borradores de parche en tareas de repositorio que después revisa un ingeniero, no como sustituto de la revisión humana.
- Preprocesado de bug reports: dado un fragmento de código y un mensaje de error de simulación, el modelo produce una hipótesis de causa raíz que acelera el triaje en equipos de verificación.

## Benchmarks y rendimiento

Resultados publicados por el autor, evaluados localmente. La columna de la variante `signoff-4b-sft` es la que corresponde a esta ficha.

| Modelo | Signoff-Bench-60 Pass@1 | Signoff-60 Compile | VerilogEval-v2 Pass@1 (think/CoT) | VerilogEval-v2 Compile | CVDP cid016 Pass@1 |
|---|---|---|---|---|---|
| Qwen3.5-4B (base) | 35,00% (21/60) | 61,67% (37/60) | 42,95% (67/156) | 61,54% (96/156) | 0,00% (0/35) |
| signoff-4b-sft (v1) | 88,33% (53/60) | 95,00% (57/60) | 60,26% (94/156) | 82,69% (129/156) | 22,86% (8/35) |
| signoff-4b-dpo (v1) | 93,33% (56/60) | 100,0% (60/60) | 64,10% (100/156) | 89,10% (139/156) | 22,86% (8/35) |
| signoff-4b-v2-sft | 83,33% (50/60, greedy) | 100,0% (60/60) | 42,95% (67/156, CoT) | 85,26% (133/156) | 28,57% (10/35) |
| Qwen3.5-397B (profesor de referencia) | 96,67% (58/60) | 96,67% (58/60) | No disponible | No disponible | No disponible |

Ablación de razonamiento (modo directo frente a think nativo):

| Modelo | VerilogEval-v2 directo (no-think) | VerilogEval-v2 think nativo / CoT | Delta |
|---|---|---|---|
| Qwen3.5-4B (base) | 27,56% (43/156) | 42,95% (67/156) | +15,39 pts |
| signoff-4b-sft (v1) | 48,08% (75/156) | 60,26% (94/156) | +12,18 pts |
| signoff-4b-dpo (v1) | 48,72% (76/156) | 64,10% (100/156) | +15,38 pts |
| signoff-4b-v2-sft | 51,92% (81/156) | 42,95% (67/156, CoT inducido) | -8,97 pts |

Paridad de cuantización (medida sobre la variante v2-SFT):

| Cuantizacion | Tamano aproximado | Signoff-60 (greedy) | VerilogEval-v2 (no-think) |
|---|---|---|---|
| Q4_K_M | ~2,7 GB | 83,33% (50/60, 100% compilación) | 51,92% (81/156) |
| Q8_0 | ~4,3 GB | 83,33% (50/60, 100% compilación) | 51,28% (80/156) |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,7 GB en Q4_K_M y 4,3 GB en Q8_0, a los que hay que sumar la memoria del contexto y del runtime.
- Cabe en GPU de consumo estándar de 6-8 GB de VRAM según el propio autor; también puede ejecutarse en CPU mediante `llama.cpp`.
- GPU recomendadas: cualquier GPU consumer con al menos 6 GB de VRAM para Q4_K_M; para Q8_0 conviene disponer de 8 GB o más. No se documentan requisitos para A100, H100 ni RTX 4090, ni se aportan datos de latencia o throughput.
- Opciones de despliegue: Ollama (flujo documentado con `ollama create` y `ollama run`) y `llama.cpp`. No se documenta soporte de vLLM ni TGI.
- El modelo se distribuye en safetensors (repo de 3,1 GB) y GGUF, por lo que la inferencia local no requiere GPU de centro de datos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento RTL | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| signoff-4b-sft | 4,21B | No disponible | 88,33% Signoff-60; 60,26% VerilogEval-v2; 22,86% CVDP cid016 | Apache-2.0 | Hugging Face, GGUF, Ollama |
| signoff-4b-dpo | 4,21B | No disponible | 93,33% Signoff-60; 64,10% VerilogEval-v2; 22,86% CVDP cid016 | Apache-2.0 | Hugging Face (misma familia) |
| signoff-4b-v2-sft | 4,21B | No disponible | 83,33% Signoff-60; 51,92% VerilogEval-v2 no-think; 28,57% CVDP cid016 | Apache-2.0 | Hugging Face (misma familia) |
| Qwen3.5-4B (base) | 4B | No disponible | 35,00% Signoff-60; 42,95% VerilogEval-v2; 0,00% CVDP cid016 | No disponible en esta ficha | Hugging Face |

No se dispone de datos de benchmarks de modelos de terceros especializados en RTL para una comparación cruzada; la comparativa se limita a las variantes de la misma familia y al modelo base.

## Limitaciones y advertencias

- Diseñado como asistente de depuración RTL que debe emparejarse siempre con verificación determinista (`iverilog -Wall`, Verilator, `vvp`); el RTL generado debe validarse con simulación y herramientas de signoff antes de su uso.
- La reparación de repositorios multifichero sigue siendo difícil a escala 4B: 22,86% en CVDP cid016 frente al 93,33% de la variante DPO en depuración de un solo fichero.
- Solo se documenta soporte de inglés; no hay evidencia de capacidades multilingües.
- No se documenta la longitud de contexto soportada, lo que impide planificar su uso con ficheros RTL extensos o repositorios grandes.
- Riesgo de alucinación inherente a un modelo de 4B: puede generar código sintácticamente plausible pero funcionalmente incorrecto, de ahí la necesidad de compilación y simulación obligatorias.
- No se documentan sesgos específicos más allá de los heredados del modelo base Qwen3.5-4B.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre la corrección del código generado en flujos de producción.
- El modelo se publicó en el marco de un challenge y tiene un historial de adopción muy bajo (31 descargas, 0 likes), por lo que carece de validación independiente de terceros.
- No se documentan capacidades de tool calling ni de agentes, lo que limita su integración en pipelines automatizados más allá de la generación de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MishraJi1204/signoff-4b-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios de código o demos adicionales.
