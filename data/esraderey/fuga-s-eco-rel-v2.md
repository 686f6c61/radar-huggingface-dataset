# esraderey/fuga-s-eco-rel-v2

## Resumen

FUGA-S v2 eco_rel es un modelo de lenguaje para música simbólica desarrollado por el usuario esraderey. Se trata de un transformer solo decodificador de 151,7 millones de parámetros entrenado sobre un corpus de 20.066 piezas de dominio público extraídas de music21 (folclore, polifonía renacentista y barroca, entre otras fuentes). Genera piezas tonales de 8 a 16 compases en forma de notas cuantizadas, con operadores explícitos de repetición (ECO/ECOR) y un marco tonal relativo.

El checkpoint publicado corresponde a la corrida `wsd_8000`, con 8.000 pasos de entrenamiento y 58,3 millones de tokens vistos. La relevancia de este modelo radica en su enfoque especializado: en lugar de un LLM generalista, es un modelo compacto y determinista para generación simbólica de música, con decodificación restringida por gramática y un intérprete expresivo (FUGA-I) que renderiza MIDI y WAV. Su licencia MIT y su tamaño lo hacen viable en hardware de consumo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer solo decodificador con RMSNorm, RoPE (un eje por índice de compás en una cabeza kv), GQA, QK-norm, SwiGLU y embeddings atados |
| Parámetros totales | 151.689.984 (151,7M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (modelo de música simbólica, no de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 0,6 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer solo decodificador con normalización RMSNorm, atención con GQA, QK-norm, RoPE con un eje por índice de compás en una cabeza kv, activación SwiGLU y embeddings atados. El tokenizador opera por compás y parte, con operadores ECO/ECOR para repetición explícita y un marco tonal relativo (modo `eco_rel`). La decodificación está restringida por gramática, lo que garantiza la validez sintáctica de las piezas generadas.

El entrenamiento se realizó sobre 20.066 piezas de dominio público extraídas de music21, con partición train/val/test estable por clúster invariante u origen. Se cuantizó a 12 ticks por negra. La corrida `wsd_8000` usó AdamW con lr 0,0006, decaimiento 0,1, dropout 0,3 y programación WSD (warmup, stable, decay) durante 8.000 pasos, en cuda con bf16, acumulando 58,3 millones de tokens vistos. La selección del checkpoint se fijó antes de entrenar: menor bits por nota en validación completa, sin que el test interviniera en la elección.

## Capacidades

- Generación de música simbólica tonal de 8 a 16 compases en formato de notas cuantizadas (12 ticks por negra).
- Operadores explícitos de repetición (ECO/ECOR) para estructurar motivos musicales.
- Marco tonal relativo que permite generar en distintas tonalidades.
- Decodificación restringida por gramática para garantizar validez sintáctica.
- Renderizado a MIDI y WAV mediante el intérprete expresivo FUGA-I, con estilos `plano`, `neutro`, `romantico` y `mecanico`.
- Generación por lotes con control de semilla, temperatura y top-p.
- No soporta tool calling, agentes, visión, audio ni capacidades multilingües de texto.

## Casos de uso

- Generación de piezas breves para prototipado musical: el modelo produce piezas de 8 a 16 compases en segundos, útil para explorar ideas melódicas antes de una composición humana.
- Educación musical: generar ejemplos de armonía tonal en distintas tonalidades para ilustrar conceptos de escala, repetición y estructura en el aula.
- Creación de bandas sonoras para videojuegos o aplicaciones: piezas cortas y deterministas (con semilla fija) que pueden regenerarse de forma reproducible en tiempo de ejecución.
- Investigación en generación simbólica: el modelo sirve como línea base compacta (151,7M) para experimentos de música simbólica, con métricas documentadas de bits por nota y detección de copia.
- Generación de datasets sintéticos de música: producir piezas etiquetadas para entrenar o evaluar otros modelos musicales, con control de tonalidad y estructura.
- Integración en pipelines de composición asistida: mediante la API de Python (`fuga.sample`), el modelo puede insertarse en un flujo que genere MIDI, lo interprete con FUGA-I y lo exporte a WAV para revisión humana.
- Prototipado de estilos de interpretación: el intérprete FUGA-I permite comparar estilos expresivos (`plano`, `neutro`, `romantico`, `mecanico`) sobre la misma pieza generada.

## Benchmarks y rendimiento

| Conjunto | Bits por nota |
|---|---|
| Validación completa (1735 trozos) | 3,084 |
| Test completo (1768 trozos) | 2,977 |

Referencias del proyecto sobre los mismos conjuntos: FUGA-S a 700 pasos 4,49 (val) / 4,87 (test); nano (2,5M) 5,25 (val). El contraste pre-registrado entre el mejor presupuesto corto y el mejor checkpoint de la corrida larga, pareado por pieza en test (975 piezas), fue de -0,0716 [-0,0875; -0,0560] bits por nota (IC95 < 0).

Métricas de muestras (12 piezas de 16 compases, semillas 0 a 11, temperatura 1,0, top-p 0,95):

| Medida | Generado | Real (test frente a train) |
|---|---|---|
| Copia de ventanas de 4 compases presentes en train | 0,000 (máximo por pieza) | 0,010 |
| Copia de ventanas de 2 compases | 0,000 | 0,023 |
| Notas en la escala declarada | 0,969 | 0,958 |
| Repetición de segmentos (ventana de 32 compases) | 0,344 | 0,275 |
| Piezas en modo mayor | 10 de 12 | 73 % del corpus |

Auditoría RFC-FUGA-3: compuerta automática `ECH/D7 + GIM` aprobada (λ_max=14 frente a umbral 28, bucles D7=0, anomalía ECH mediana 1,5175).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 151,7M de parámetros en bf16, el peso ocupa aproximadamente 0,3 GB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el entrenamiento se realizó en cuda con bf16. Cualquier GPU con al menos 2-4 GB de VRAM debería ser suficiente para inferencia.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU moderna (RTX 3060, RTX 4090, etc.), aunque no hay datos publicados de requisitos mínimos.
- Opciones de despliegue: el repo incluye el paquete `fuga/` con `fuga.sample` para carga y muestreo desde Python; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| FUGA-S v2 eco_rel | 151,7M | 1024 tokens | MIT | Hugging Face (esraderey/fuga-s-eco-rel-v2) |
| FUGA-S (700 pasos) | No disponible | No disponible | MIT (proyecto) | Referencia interna del proyecto |
| FUGA nano | 2,5M | No disponible | MIT (proyecto) | Referencia interna del proyecto |

No se dispone de comparativas con otros modelos de música simbólica externos en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación musical: aunque la decodificación restringida por gramática garantiza validez sintáctica, no se han documentado evaluaciones de coherencia armónica más allá de las métricas de escala y repetición.
- Sesgo de modo: 10 de 12 piezas generadas están en modo mayor, frente al 73 % del corpus real; el modelo tiende a sobrerepresentar el modo mayor.
- Repetición de segmentos: la tasa de repetición en ventana de 32 compases es 0,344 en generado frente a 0,275 en real, lo que indica una tendencia a repetir más que el corpus.
- Limitación de contexto: 1024 tokens, suficiente para piezas de 8-16 compases pero no para obras largas.
- Idiomas: no aplica; es un modelo de música simbólica, no de texto.
- Licencia MIT: permite uso comercial, pero el corpus de entrenamiento es de dominio público y las piezas generadas no reproducen ventanas de 2 ni 4 compases del corpus según el detector.
- Cero descargas y cero likes en el momento de la ficha; el modelo es muy reciente y no ha sido validado por la comunidad.
- No se han publicado resultados de benchmarks comparativos con modelos externos.

## Enlaces

- Hugging Face: https://huggingface.co/esraderey/fuga-s-eco-rel-v2
- Repositorio GitHub: https://github.com/esraderey/fuga
- Archivos de muestra en el repo: `muestras/muestra_11_romantico.wav`, `muestras/muestra_11_romantico.mid`, `muestras/muestra_04_romantico.wav`, `muestras/muestra_04_romantico.mid`
- Resumen de transparencia EU AI Act: `resumen_eu_ai_act.json` (adjunto en el repo cuando hay datos disponibles)
