# ChukarAI/SDT

## Resumen

SDT (Surgical Dual-Ternary) es un método de cuantización post-entrenamiento (PTQ) para modelos de lenguaje pequeños, desarrollado por ChukarAI (Nikan Wystāf). No se distribuye un modelo nuevo, sino una técnica que convierte pesos en formato ternario de 1,58 bits (dos planos ternarios combinados) y reserva un segundo plano ternario de forma selectiva en las matrices más sensibles, manteniendo la inferencia libre de multiplicaciones (solo sumas y restas).

El trabajo se ha evaluado sobre la familia Qwen3 (1.7B, 4B y 8B) y sobre Tucy A Chat 4B, con resultados medidos a partir de ficheros exportados reales. El punto fuerte es la combinación de asignación elástica de precisión (matrices sensibles promovidas a GPTQ INT4) con destilación de conocimiento, codificación entrópica rANS y una contabilidad exacta de bytes, lo que permite igualar o superar ligeramente el presupuesto de tamaño de Q3_K_S con menor divergencia KL en el caso de 1.7B.

Es relevante ahora porque propone una vía práctica para llevar modelos de 1.7B a 8B a dispositivos con recursos limitados sin reentrenamiento completo, con métricas reproducibles (KLD, perplejidad, MMLU) y un objetivo explícito de decodificación en teléfono. El repositorio de Hugging Face todavía no publica pesos de modelo; contiene la documentación, figuras y el borrador del artículo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Método de cuantización PTQ sobre transformers (Qwen3 y Tucy A Chat); pesos en planos ternarios (1,58 bits) más matrices selectivas en GPTQ INT4 |
| Parámetros totales | No aplica al método; modelos evaluados: Qwen3-1.7B, Qwen3-4B, Qwen3-8B y Tucy A Chat 4B |
| Parámetros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Ternaria dual (1,58 bits), GPTQ INT4 selectivo por matriz, codificación entrópica rANS sin pérdida |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible; el repositorio indica 0,0 GB y que aún no se publican modelos |

## Arquitectura y entrenamiento

SDT parte de modelos transformer preentrenados y aplica cuantización post-entrenamiento sin reentrenar el modelo base. La mayoría de las matrices se almacenan en un plano ternario de 1,58 bits y, donde la sensibilidad lo exige, se añade un segundo plano ternario («dual-ternary»). Sobre esa base se aplica una asignación elástica de precisión: las matrices más sensibles se promueven a GPTQ INT4 bajo una contabilidad exacta de bytes, y el presupuesto liberado por la codificación entrópica rANS se reinvierte en más lotes elásticos con destilación de conocimiento (KD) validada en sesiones independientes. En el fichero final de Qwen3-1.7B hay 121 matrices en INT4 y 75 en ternaria dual.

El proceso incluyó varias fases documentadas: corrección del punto de operación (cobertura completa del segundo plano con vocabulario comprimido en lugar de cobertura parcial con cabeza en fp16), entrenamiento de escalas y normas on-policy como principal mecanismo de recuperación, selección de checkpoints con datos held-out, GSQ secuencial sobre 28 bloques y ajuste fino ligero (QAT) en algunas variantes. Se descartaron explícitamente varias vías por no aportar mejora: corrección de sesgo, modulación CAT-Q, rotación, Dynamic KL, Stage B STE, calibración AYOT, Hessiano de deriva, GPTAQ one-shot, Qronos one-shot y colocación de escalas RoleQ.

## Capacidades

- Cuantización ternaria post-entrenamiento sin reentrenamiento completo del modelo base.
- Inferencia sin multiplicaciones: sumas y restas en lugar de productos.
- Asignación elástica de precisión por matriz (ternaria dual frente a GPTQ INT4) con contabilidad exacta de bytes.
- Codificación entrópica sin pérdida (rANS) para reducir tamaño de fichero sin alterar pesos ni KLD.
- Destilación de conocimiento desde el modelo profesor para recuperar calidad tras la cuantización.
- Métricas de evaluación publicadas: divergencia KL respecto al profesor, perplejidad, MMLU y presupuesto de bytes frente a Q3_K_S.
- Compatibilidad con modelos de la familia Qwen3 (1.7B, 4B, 8B) y con Tucy A Chat 4B.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento en la información disponible.

## Casos de uso

- Despliegue en dispositivos móviles: el método está orientado a inferencia on-device; se midió decodificación de 6,4 tokens por segundo en un teléfono para el fichero Qwen3-1.7B no empaquetado en checkpoint con KLD 0,28205, frente a 8,2 tokens por segundo de Q3_K_S en el mismo teléfono.
- Ajuste de modelos de 1.7B a presupuestos de memoria estrictos: el fichero final ocupa 866.497.621 bytes, 755.179 bytes por debajo de Q3_K_S (867.252.800 bytes), con KLD 0,11878 frente a 0,19350 registrado para Q3_K_S.
- Reducción de tamaño de modelos de 4B y 8B: los ficheros SDT quedan por debajo del presupuesto de bytes de Q3_K_S (1.863.284.886 bytes para 4B y 3.756.496.693 bytes para 8B), con KLD de 0,13384 y 0,15283 respectivamente.
- Evaluación comparativa de esquemas de cuantización: el repositorio incluye métricas homogéneas (KLD, perplejidad, MMLU, bytes) que permiten comparar SDT frente a Q3_K_S y frente a variantes históricas del propio método.
- Integración en pipelines de cuantización de terceros: al ser un procedimiento PTQ documentado con código en GitHub, puede aplicarse a modelos existentes y verificarse con las métricas publicadas antes de distribuir los pesos.
- Reproducción de investigación: el borrador del artículo (`sdt-paper-draft.md`), las figuras y el código están disponibles para validar la progresión histórica de KLD (de 0,69633 a 0,11878 en 1.7B).
- Pruebas de inferencia en Apple MLX: Tucy A Chat 4B obtuvo KLD 0,17432 con loop2 y 0,16797 con loop4 en conjunto canónico held-out, con fuga de identidad nula; la paridad en teléfono y MLX está sin medir.

## Benchmarks y rendimiento

| Modelo / fichero | Bytes | KLD desde fichero | Perplejidad | MMLU | Notas |
|---|---:|---:|---:|---:|---|
| Qwen3-1.7B SDT final | 866.497.621 | 0,11878 | 23,1654 | No medido (v3 previo: 0,4280) | 755.179 bytes por debajo de Q3_K_S; profesor: perplejidad 21,1796 |
| Qwen3-1.7B Q3_K_S (control registrado) | 867.252.800 | 0,19350 | No disponible | No disponible | Comparación de bytes y KLD registrada |
| Qwen3-4B SDT | 1.863.284.886 | 0,13384 | 25,4094 | 0,5930 | Por debajo del presupuesto de bytes de Q3_K_S |
| Qwen3-8B SDT | 3.756.496.693 | 0,15283 | 19,1016 | 0,6579 (750/1140) | Control Q3_K_S registrado 2026-12-25, no misma sesión: KLD 0,10398, perplejidad 12,0028, MMLU 0,7123 |
| Tucy A Chat 4B | 1.999.511.290 | 0,17432 (loop2) / 0,16797 (loop4) | No disponible | No disponible | Conjunto canónico held-out; fuga de identidad cero |

Progresión histórica de KLD en el 1.7B antes de la asignación elástica: 0,69633 → 0,43345 → 0,40526 → 0,38282 → 0,38144 → 0,35844 → piloto GSQ 0,33130 → GSQ completo 0,32450. Con asignación elástica (8 matrices INT4): 0,29283; con destilación adicional y holgura entrópica: 0,17190 y finalmente 0,11878.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,87 GB para Qwen3-1.7B, 1,86 GB para Qwen3-4B y 3,76 GB para Qwen3-8B, según el tamaño real de los ficheros exportados (más overhead de contexto y activaciones, no cuantificado).
- GPU recomendadas: no se especifican en la información disponible; por tamaño, los ficheros de 1.7B y 4B caben en GPU de consumo, y el de 8B (~3,76 GB) también cabe en tarjetas con 8 GB o más, aunque el rendimiento real no está medido.
- Cabe en GPU de consumo: los tres tamaños están dentro del rango de tarjetas de 8 GB; no hay mediciones de throughput en GPU en la información proporcionada.
- Opciones de despliegue: no se documentan integraciones concretas (vLLM, llama.cpp, Ollama, TGI); sí se mencionan decodificación en teléfono y prueba en Apple MLX (paridad sin medir).
- Latencia y throughput: 6,4 tokens por segundo en teléfono con el fichero Qwen3-1.7B no empaquetado (checkpoint con KLD 0,28205), frente a 8,2 tokens por segundo de Q3_K_S en el mismo dispositivo. El fichero empaquetado residente está construido pero su rendimiento en teléfono no se ha medido. Tiempo de cuantización GSQ completo en 1.7B: 531 minutos, 3,9619 bpw totales.

## Comparativa con modelos similares

| Modelo / método | Tamaño | KLD | Perplejidad | MMLU | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| Qwen3-1.7B SDT final | 866.497.621 B | 0,11878 | 23,1654 | No medido (v3: 0,4280) | Apache 2.0 | Sin pesos publicados aún |
| Qwen3-1.7B Q3_K_S | 867.252.800 B | 0,19350 | No disponible | No disponible | Apache 2.0 | Disponible en GGUF |
| Qwen3-4B SDT | 1.863.284.886 B | 0,13384 | 25,4094 | 0,5930 | Apache 2.0 | Sin pesos publicados aún |
| Qwen3-8B SDT | 3.756.496.693 B | 0,15283 | 19,1016 | 0,6579 | Apache 2.0 | Sin pesos publicados aún |
| Qwen3-8B Q3_K_S (control 2026-12-25, no misma sesión) | No disponible | 0,10398 | 12,0028 | 0,7123 | Apache 2.0 | Disponible en GGUF |

La ventaja de SDT está demostrada con claridad únicamente en 1.7B, donde supera a Q3_K_S en KLD con un fichero más pequeño. En 8B, el control Q3_K_S es mejor en las tres métricas, aunque no se ejecutó en la misma sesión. Para 4B no hay control Q3_K_S de la misma sesión.

## Limitaciones y advertencias

- No se ha publicado ningún modelo en el repositorio de Hugging Face; el contenido es documentación, figuras y borrador de artículo. El tamaño del repositorio es de 0,0 GB.
- El objetivo de KLD a largo plazo de 0,09 no se ha alcanzado (mejor resultado: 0,11878 en 1.7B).
- El rendimiento en teléfono medido (6,4 tokens por segundo) corresponde a un fichero anterior con KLD 0,28205, no al fichero final; el fichero empaquetado residente está construido pero sin medición en teléfono.
- En 8B, SDT está por detrás de Q3_K_S en KLD, perplejidad y MMLU frente al control registrado el 2026-12-25; no se reclama victoria de calidad a igual tamaño para 4B ni 8B.
- Los controles Q3_K_S de 4B y 8B no se repitieron en la misma sesión, por lo que la comparación no es estrictamente controlada.
- La paridad en teléfono y Apple MLX para Tucy A Chat 4B no está medida.
- El método requiere GPU y tiempo significativo de cuantización (531 minutos para GSQ completo en 1.7B) y depende de destilación desde el modelo profesor para recuperar calidad.
- El único idioma declarado es inglés; se desconoce el comportamiento en castellano.
- No hay datos de longitud de contexto, esquemas de cuantización para otros formatos (GGUF, MLX, etc.) ni resultados de benchmarks estándar como HumanEval o GSM8K.
- La licencia Apache 2.0 cubre el material del repositorio, pero los pesos derivados de modelos base quedan sujetos también a la licencia de dichos modelos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ChukarAI/SDT
- Código y resultados completos: https://github.com/ChukarAI/SDT
- Borrador del artículo: `sdt-paper-draft.md` dentro del repositorio (sin URL directa disponible en la información proporcionada)
