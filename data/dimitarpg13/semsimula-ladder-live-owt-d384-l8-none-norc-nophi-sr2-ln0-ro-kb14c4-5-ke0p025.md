# dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-ln0-ro-kb14c4-5-ke0p025

## Resumen

`semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-ln0-ro-kb14c4-5-ke0p025` es un modelo de lenguaje experimental de tipo "conservative language model", desarrollado por el usuario de Hugging Face dimitarpg13 dentro de la línea de investigación SemSimula. No es un transformer: no emplea bloques de atención, sino una formulación inspirada en mecánica lagrangiana con un potencial escalar, métrica de Jacobi y geodésicas riemannianas, integrada de forma exacta y evaluada con un integrador tipo BAOAB sobre un espacio de Fock. El problema que aborda es de investigación básica: estudiar si una penalización de energía cinética sobre el "paseo" de profundidad variable (de capas 1 a 7) mejora la consistencia entre paseos finos y gruesos.

La variante concreta (brazo KB-KE, generación 3) parte del checkpoint del modelo SR2-NP-L8-LN0 en el paso 22.500 y entrena hasta el paso 32.500 sobre los mismos lotes de OpenWebText, añadiendo al loss del paseo fino un término λ·E con λ = 0,025. El resultado principal es que la penalización reduce un tercio la energía cinética y acerca los paseos gruesos al fino, pero empeora la perplejidad en todos los recuentos de pasos salvo N = 7, donde queda a la par con el brazo KB.

Es relevante ahora por su carácter preregistrado y de ablación controlada: incluye resultados detallados de perplejidad y energía cinética a distintos recuentos de pasos (4, 5, 6, 7, 8, 9, 10, 12, 14, 21 y 28) sobre 12 lotes de validación de 4 × 512 tokens. No obstante, su uso práctico es limitado: el propio autor recomienda el brazo KB para uso general y publica este modelo como registro de la penalización cinética.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer, sin atención; modelo de lenguaje conservativo con potencial escalar, mecánica lagrangiana, geodésicas riemannianas con métrica de Jacobi e integrador exacto BAOAB en espacio de Fock |
| Parametros totales | no disponible (dimensión d = 384 y 8 capas según la nomenclatura del ID, sin recuento explícito de parámetros) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | Checkpoint de PyTorch (library_name: pytorch); tamaño del repo 0,3 GB |

## Arquitectura y entrenamiento

El modelo pertenece a la generación 3 de la familia SemSimula y se describe como un "conservative language model" sin bloques de atención. La formulación es física: un potencial escalar (anisotrópico gaussiano), métrica de Jacobi sobre variedad riemanniana, energía cinética definida como E = Σ‖Δh‖² / (d τ), e integración exacta mediante el esquema BAOAB en un espacio de Fock. La profundidad es variable: la capa 0 mantiene un único paso entrenado y las capas 1 a 7 se recorren en N pasos, controlados por el atributo `depth_walk` del modelo. Con N = 7 se reproduce el paseo del modelo base.

El entrenamiento parte del checkpoint completo de SR2-NP-L8-LN0 en el paso 22.500 y continúa hasta el paso 32.500 sobre los mismos lotes de Skylion007/openwebtext, con presupuesto de tokens emparejado. Cada paso del optimizador recorre cada lote dos veces: un paseo fino de 14 pasos que suma al loss de lenguaje el término λ·E (λ = 0,025, E promedio sobre tokens y pasos posteriores a la capa 0), y un paseo grueso de 4 o 5 pasos que combina 0,3 veces su propio loss de lenguaje con su divergencia KL respecto al paseo fino. La métrica de evaluación es la perplejidad. El objetivo de la penalización cinética, inspirado en la regularización de flujos continuos de Finlay et al. (ICML 2020), es hacer que los paseos gruesos sigan trayectorias más rectas y próximas al paseo fino.

## Capacidades

- Generación de texto en inglés mediante el atributo `depth_walk` como control de profundidad de cómputo (N de 4 a 28 pasos sobre las capas 1 a 7).
- Evaluación de perplejidad como métrica principal; no se reportan benchmarks de tareas.
- Profundidad variable ajustable en tiempo de inferencia (con `reencode_velocity = True`, valor por defecto, necesario para que el paseo sea correcto).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe: solo inglés.
- No hay etiquetas think ni modo de razonamiento extendido documentado.

## Casos de uso

- Investigación en arquitecturas no transformer: replicar la ablación de profundidad variable con la penalización cinética y comparar frente al brazo KB y al modelo base SR2-NP-L8-LN0 usando los mismos lotes de validación.
- Estudio de regularización de flujos e integradores: analizar la relación entre energía cinética del paseo, divergencia KL entre paseos fino y grueso y perplejidad, con datos ya publicados a 4, 5, 6, 7, 8, 9, 10, 12, 14, 21 y 28 pasos.
- Validación de esquemas de integración física (BAOAB, integrador exacto, métrica de Jacobi): utilizar el checkpoint como punto de partida para probar variantes del integrador en un modelo de lenguaje pequeño (d = 384, 8 capas).
- Reproducción de estudios preregistrados: el modelo documenta tres predicciones preregistradas que se cumplieron, por lo que sirve como artefacto de reproducibilidad en metodología de ablaciones controladas.
- Docencia e ilustración de modelos de energía basados en física: demostrar con un checkpoint real de 0,3 GB cómo un modelo de lenguaje sin atención puede generar texto y ser evaluado con perplejidad.
- Análisis de eficiencia en profundidad variable: medir el coste/beneficio de reducir pasos de 14 a 4 o 5, sabiendo que la perplejidad empeora en torno a 0,013 nats respecto al paseo de 14 pasos propio del modelo.

## Benchmarks y rendimiento

Los datos publicados son de perplejidad y energía cinética en el paso 31.000 (mejor evaluación del modelo y del brazo KB), sobre 12 lotes de 4 × 512 tokens de validación de la celda Cell 6b-7.

| Pasos N sobre capas 1 a 7 | 4 | 5 | 7 | 10 | 14 | 21 | 28 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Perplejidad de este modelo | 49,48 | 49,09 | 49,64 | 48,84 | 48,84 | 48,93 | 48,98 |
| Perplejidad del brazo KB | 49,37 | 48,96 | 49,63 | 48,68 | 48,67 | 48,75 | 48,81 |
| Diferencia frente al brazo KB (nats) | 0,0022 | 0,0026 | 0,0004 | 0,0033 | 0,0034 | 0,0036 | 0,0035 |
| Diferencia frente a SR2-NP-L8-LN0 a 7 pasos (nats) | 0,018 | 0,010 | 0,022 | 0,005 | 0,005 | 0,007 | 0,008 |
| Energía cinética de este modelo | 0,441 | 0,452 | 0,425 | 0,468 | 0,463 | 0,439 | 0,432 |
| Energía cinética del brazo KB | 0,610 | 0,627 | 0,617 | 0,712 | 0,716 | 0,677 | 0,660 |

Brecha frente al paseo de 14 pasos propio de cada modelo, en nats:

| Pasos | 6 | 7 | 8 | 9 | 10 | 12 |
|---|---:|---:|---:|---:|---:|---:|
| Este modelo | 0,0082 | 0,0164 | 0,0028 | 0,0010 | 0,0001 | 0,0002 |
| Brazo KB | 0,0110 | 0,0194 | 0,0035 | 0,0016 | 0,0002 | 0,0003 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 0,3 GB, por lo que la inferencia en precisión de checkpoint cabe con holgura en cualquier GPU consumer con 4 GB o más, y el autor indica que parte de las lecturas se realizaron en CPU.
- GPU recomendadas: no disponible; por el tamaño (d = 384, 8 capas), cualquier RTX 3060 o superior es sobrada. No se reportan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con más de 4 GB de VRAM; también ejecuta en CPU, según la evaluación publicada.
- Opciones de despliegue: PyTorch directamente con la clase del modelo y los atributos `depth_walk` y `reencode_velocity`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y el pipeline no transformer la hace improbable sin portado.
- Latencia y throughput: no disponibles; el coste computacional crece con el número de pasos N del paseo sobre las capas 1 a 7 (el autor evalúa N de 4 a 28).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| Este modelo (KB-KE) | d = 384, 8 capas (recuento no disponible) | no disponible | 48,84 a 14 pasos (49,64 a 7 pasos) | CC BY 4.0 | Hugging Face, 187 descargas |
| Brazo KB (KB14-C4-5) | misma familia | no disponible | 48,67 a 14 pasos (49,63 a 7 pasos) | CC BY 4.0 | Hugging Face |
| SR2-NP-L8-LN0 | misma familia | no disponible | la peor de las tres en 7 pasos (+0,022 nats frente a este modelo) | CC BY 4.0 | Hugging Face |

No se dispone de comparaciones con transformers de tamaño equivalente; el autor advierte explícitamente de que no ha entrenado ningún transformer con este objetivo y que los resultados de LayerDrop y LayerSkip no constituyen ventaja demostrada del diseño.

## Limitaciones y advertencias

- Uso recomendado por el propio autor: el brazo KB es mejor en todos los recuentos salvo N = 7; este modelo se publica como registro de la penalización cinética, no como modelo de uso general.
- La penalización cinética empeora la perplejidad en todos los recuentos salvo 7 (entre 0,002 y 0,004 nats respecto al brazo KB, con errores estándar de 0,0004 a 0,0006), y el paseo fino pierde 0,0034 nats.
- `depth_walk` no se guarda con los pesos: si se deja en `None`, se ejecuta el paseo entrenado de 7 pasos, precisamente el recuento donde el knob falla respecto al brazo KB.
- `reencode_velocity` debe mantenerse en `True` (valor por defecto); en caso contrario, el paseo es incorrecto.
- El entrenamiento es experimental y de investigación: no se documentan procedimientos de alineación como RLHF o DPO, por lo que son previsibles sesgos de OpenWebText y alucinaciones no mitigadas.
- Solo inglés; no se documenta longitud de contexto máxima.
- La licencia CC BY 4.0 permite uso comercial con atribución, pero el modelo no está pensado para producción: procede de un estudio de ablación preregistrado y su métrica de referencia es la perplejidad.
- La nomenclatura del ID contiene sufijos de configuración (`d384-l8-none-norc-nophi-sr2-ln0-ro-kb14c4-5-ke0p025`) cuyo significado completo no se detalla en la información disponible.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-ln0-ro-kb14c4-5-ke0p025)
- [Brazo KB (KB14-C4-5)](https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-ln0-ro-kb14c4-5)
- [Modelo base SR2-NP-L8-LN0](https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-ln0-ro)
- [Colección SemSimula gen 3 variable-depth](https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-variable-depth-6b19a6d3d629280183be7439)
- [Notas de diagnóstico de la escalera de profundidad](https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Ladder_Notebook_Diagnostic_Cells.md#n-cell-6b-7)
- [Dataset Skylion007/openwebtext](https://huggingface.co/datasets/Skylion007/openwebtext)
- [LayerDrop (arXiv:1909.11556)](https://arxiv.org/abs/1909.11556)
- [LayerSkip (arXiv:2404.16710)](https://arxiv.org/abs/2404.16710)
