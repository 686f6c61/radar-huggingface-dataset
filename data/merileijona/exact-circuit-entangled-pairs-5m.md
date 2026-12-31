# merileijona/exact-circuit-entangled-pairs-5m

## Resumen

`merileijona/exact-circuit-entangled-pairs-5m` es un modelo de lenguaje especializado, desarrollado por el usuario merileijona (proyecto `exact-circuit-specialists`), que genera programas OpenQASM 2.0 completos para un contrato concreto de preparación de estados cuánticos: cuatro qubits en dos pares entrelazados disjuntos, con cualquiera de los tres emparejamientos posibles. El modelo parte de pesos aleatorios (sin preentrenamiento) y se entrena únicamente con ejemplos sintéticos del dataset `merileijona/exact-circuit-specialists-gen2-training`.

Es un decoder GPT-2 de 5.253.376 parámetros, seis capas, cuatro cabezas de atención, anchura oculta 256 y anchura de feed-forward 1.024, con un tokenizador BPE propio de 1.497 tokens. Su relevancia es metodológica: demuestra que un modelo diminuto y entrenado desde cero puede producir, con verificación por simulación ideal de vectores de estado, circuitos exactos para una familia estrecha de estados, lo que sirve como referencia para estudiar especialización extrema, verificación automática y generalización fuera de distribución.

Se publica como research preview (versión v2.0.0-preview.1 de la generación 2), sin descargas ni likes en el momento de la consulta, y con licencia no especificada en el Hub. No es un modelo de propósito general: su utilidad está ligada a la familia de contratos descrita y a un pipeline de ejecución y verificación concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder GPT-2 (transformer causal), 6 capas, 4 cabezas, hidden 256, FFN 1.024 |
| Parametros totales | 5.253.376 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 posiciones (presupuesto de entrada de 256 tokens incluyendo marcadores y hasta 256 tokens de salida; posiciones secuenciales) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

Arquitectura de transformer decoder estilo GPT-2 con atención causal, seis capas, cuatro cabezas de atención, dimensión oculta 256 y feed-forward de 1.024, entrenado desde cero con semilla 41003 y pesos iniciales aleatorios. El tokenizador es un byte BPE propio del proyecto con 1.497 tokens. El runner prepende BOS, añade SEP y decodifica de forma greedy hasta EOS, con un presupuesto de entrada de 256 tokens (marcadores incluidos), hasta 256 tokens de salida y 512 posiciones totales, usando posiciones secuenciales; los valores por defecto genéricos de generación de texto pueden alterar las entradas y los resultados.

El entrenamiento empleó 8.000 ejemplos sintéticos del dataset `merileijona/exact-circuit-specialists-gen2-training`, 64.000 sorteos, batch size 32 y 2.000 actualizaciones de AdamW. La función de pérdida cubre el programa completo y EOS. No se documenta RLHF, DPO ni ajuste por preferencias. La salida se evalúa con un runner que verifica la primera respuesta intacta mediante simulación ideal de vectores de estado hasta fase global, comprobando que las dos parejas entrelazadas quedan preparadas con los ángulos y fases solicitados. El hash SHA-256 de los pesos es `4accbfbcd5beeaed3bb9ea9d112823711075e4f848193f916d70c81c6c0c416e`.

## Capacidades

- Generación de texto estructurado: produce programas OpenQASM 2.0 completos con `qelib1.inc`, puertas, cables y parámetros.
- Generación de circuitos para una familia concreta: cuatro qubits en dos pares disjuntos entrelazados, con los tres emparejamientos posibles.
- Manejo de parámetros: multiplicadores de ángulo de mezcla de 1 a 9 y multiplicadores de fase con signo distintos de cero entre −9 y 9, en unidades de π/10.
- Salida en formato exacto con restricciones de contrato: sin cables extra, sin bits clásicos ni medidas.
- Generación autoregresiva greedy con BOS/SEP/EOS, apta para pipelines con verificación automática.
- No dispone de tool calling, ni modo de razonamiento explícito, ni visión, ni audio.
- Soporte multilingüe limitado al inglés (los prompts de ejemplo están en inglés).
- Integración con text-generation-inference y endpoints compatibles según los tags del Hub.

## Casos de uso

- Generación verificable de circuitos de preparación de estados: el modelo escribe OpenQASM 2.0 para dos pares entrelazados y el runner comprueba el resultado por simulación de vectores de estado; solo se usaría el programa si el estado de verificación es `verified`.
- Docencia y demostraciones de programación cuántica: permite mostrar cómo se descompone la preparación de `cos(t/2)|00> + exp(i*p)sin(t/2)|11>` en puertas de un conjunto estándar, con parámetros explícitos en radianes y en unidades de π/10.
- Estudio de especialización extrema: sirve como caso de control para medir cuánto conocimiento cabe en 5,25 millones de parámetros entrenados desde cero con un único contrato de tarea.
- Evaluación de pipelines de verificación automática: el par modelo más verificador (simulación ideal hasta fase global) permite analizar falsos positivos, fallos de formato y costes de comprobación en entornos CI.
- Generación de fixtures y pruebas sintéticas: el dataset y el modelo pueden producir circuitos de referencia para validar compiladores, traductores OpenQASM‑QASM3 o transpiladores, siempre que se respete el contrato de la familia.
- Investigación sobre generalización fuera de distribución: el modelo sirve para experimentar con variantes de enunciado, estilos alternativos y controles negativos, documentados en los resultados de la tabla de medición.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos con pruebas sintéticas independientes y verificación por simulación ideal:

| Prueba sintética independiente | Circuitos correctos en primera respuesta |
|---|---:|
| Desarrollo, formato exacto | 200/200 |
| Desarrollo, redacción alternativa sobre los mismos estados | 0/200 |
| Confirmación independiente bloqueada, exacta | 384/384 |
| Primer sorteo exacto posterior | 96/96 |
| Segundo sorteo exacto posterior | 96/96 |
| Primer sorteo, tres descripciones alternativas con la familia facilitada | 0/288 |

Cada sorteo exacto posterior usó 96 estados numéricos nuevos con exclusiones de grupo local; los paneles finitos no garantizan éxito en otras entradas. En el segundo sorteo, un flujo asistido separado con Qwen3.5-9B y revisión simulada, que conocía el objetivo, obtuvo 288/288 en estilos establecidos, 96/96 en formas ya probadas y 10/96 en una forma nueva de esta familia; en las diez familias, 39/480 controles nuevos llegaron a revisión y la confirmación humana independiente está pendiente. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 5,25 millones de parámetros; en fp32 ocupa aproximadamente 21 MB de pesos, y en fp16 unos 10,5 MB. La memoria dominante será la del contexto (512 posiciones) y el runtime, no los pesos.
- GPU recomendadas: cualquier GPU CUDA moderna sirve; el repositorio de referencia indica un entorno Windows CUDA para `gen2`. No se publican requisitos concretos de A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, con margen amplio, en cualquier GPU de consumo con soporte CUDA; también es viable en CPU para pruebas puntuales.
- Opciones de despliegue: librería transformers, text-generation-inference y endpoints compatibles según los tags del Hub; el flujo documentado usa `python -m gen2.download` y `python -m gen2.run` sobre requests JSONL.
- Latencia y throughput: no disponibles; el documento no aporta cifras de tiempo por petición ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| merileijona/exact-circuit-entangled-pairs-5m | 5,25 M | 512 posiciones | 384/384 en confirmación exacta bloqueada; 0/200 en redacción alternativa | no disponible | Hugging Face, research preview |
| Qwen3.5-9B (como asistente en flujo separado) | ~9 B | no disponible | 288/288 en estilos establecidos con revisión simulada; 10/96 en forma nueva | no disponible en la información | Usado como componente del flujo asistido documentado |
| GPT-2 base (referencia de arquitectura) | 124 M | 1.024 | no disponible en la información | no disponible en la información | Hugging Face |

No se dispone de más alternativas comparables dentro de la categoría de especialistas OpenQASM entrenados desde cero; el resto de datos comparativos figura como no disponible.

## Limitaciones y advertencias

- Especialización estricta: en pruebas de desarrollo, el rendimiento cae a 0/200 con redacción alternativa sobre los mismos estados y a 0/288 con descripciones alternativas de la familia, incluso facilitando la familia. No debe esperarse generalización a enunciados nuevos.
- Dependencia del formato exacto: el contrato exige OpenQASM 2.0 con `qelib1.inc`, sin cables extra, sin bits clásicos y sin medidas; cualquier variación del prompt o de los valores por defecto de generación puede invalidar la salida.
- Riesgo de alucinación en el sentido de producir programas sintácticamente plausibles pero incorrectos fuera de la distribución entrenada; la verificación por simulación ideal hasta fase global es obligatoria antes de usar el programa.
- Los paneles de evaluación son finitos y no garantizan éxito en entradas nuevas, según la propia model card.
- Sesgos conocidos: no documentados; el modelo solo maneja inglés y un dominio sintético, por lo que no se han evaluado sesgos sociales.
- Licencia no disponible en el Hub ni en la model card: no puede asumirse uso comercial sin confirmación del autor.
- Idiomas: solo inglés; los prompts en otros idiomas no están evaluados.
- Estado de investigación: etiqueta research-preview, generación 2, slot 7, fit 1; el flujo asistido con Qwen3.5-9B y revisión simulada cuenta con confirmación humana independiente pendiente.
- Posiciones secuenciales y ventana de 512 posiciones: entradas más largas o no secuenciales quedan fuera de las condiciones documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/merileijona/exact-circuit-entangled-pairs-5m
- Dataset de entrenamiento: https://huggingface.co/datasets/merileijona/exact-circuit-specialists-gen2-training
- Repositorio del proyecto (etiqueta v2.0.0-preview.1, gen2): https://github.com/juhanimerilehto/exact-circuit-specialists/tree/v2.0.0-preview.1/gen2
- Informe de resultados y limitaciones (scorecard): https://github.com/juhanimerilehto/exact-circuit-specialists/blob/v2.0.0-preview.1/gen2/REPORT.md
- Manifiesto de release: https://github.com/juhanimerilehto/exact-circuit-specialists/blob/v2.0.0-preview.1/gen2/release.json
