# mradermacher/Neona-Rocinante-12B-65-35-GGUF

## Resumen

Neona-Rocinante-12B-65-35-GGUF es la version cuantizada en formato GGUF del modelo Neona-Rocinante-12B-65-35, un merge de modelos creado por el usuario wawawawawa231 mediante la herramienta mergekit. El trabajo de cuantizacion lo ha realizado mradermacher, un conocido publicador de versiones GGUF de modelos open source. El modelo base tiene 12.247.782.400 parametros (aproximadamente 12,25 mil millones) y esta orientado al idioma ingles.

Se trata de un merge de tipo "65-35", lo que indica una combinacion ponderada de dos modelos padre con pesos del 65 % y 35 % respectivamente, aunque la model card no especifica cuales son esos modelos originales. El resultado es un modelo de arquitectura transformer densa de 12B parametros, sin informacion publicada sobre la longitud de contexto, los datos de entrenamiento ni el proceso de alineacion.

La relevancia de esta ficha radica en que ofrece el modelo en multiples niveles de cuantizacion GGUF (desde Q2_K hasta Q8_0), lo que permite ejecutarlo en hardware de consumo. Sin embargo, la ausencia de benchmarks, de licencia explicita y de documentacion tecnica detallada limita seriamente su evaluacion para uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer densa (merge de modelos, sin detalles publicados) |
| Parametros totales | 12.247.782.400 (12,25 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (repo de 84,7 GB con todos los cuantos); safetensors en el modelo base |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso de aproximadamente 12,25 mil millones de parametros, resultado de un merge de modelos realizado con mergekit. El sufijo "65-35" del nombre indica la ponderacion del merge (65 % / 35 %), pero la model card no identifica los modelos padre ni el metodo exacto de merge (linear, SLERP, TIES, DARE, etc.). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o SFT.

El trabajo de mradermacher consiste exclusivamente en la conversion del modelo base a formato GGUF y la generacion de cuantos estaticos en diez niveles distintos. La model card indica que no se han generado cuantos ponderados ni con imatrix (weighted/imatrix quants) en el momento de la publicacion, y que podrian solicitarse mediante una discusion en la comunidad. No se documenta ninguna innovacion tecnica adicional (atencion lineal, decodificacion especulativa, atencion con ventana deslizante, etc.).

## Capacidades

- Generacion de texto en ingles: el modelo esta etiquetado unicamente para el idioma ingles.
- Razonamiento y conversacion multi-turno: capacidades propias de un modelo de 12B, aunque no documentadas explicitamente.
- Generacion de codigo y matematicas: no disponible (no se documenta en la model card).
- Tool calling / function calling: no disponible (no se documenta).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se documenta).
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Despliegue local en hardware de consumo: con cuantos Q4_K_M (7,6 GB) o Q5_K_M (8,8 GB) el modelo puede ejecutarse en GPUs con 8-12 GB de VRAM mediante llama.cpp u Ollama, lo que permite experimentar con un modelo de 12B en un equipo personal.
- Prototipado de aplicaciones de chat en ingles: al ser un modelo denso de 12B, puede servir para validar flujos conversacionales antes de migrar a modelos mayores o con licencia clara.
- Generacion de texto creativo en ingles: el merge de modelos suele producir estilos de escritura particulares; util para explorar variantes creativas sin coste de API.
- Fine-tuning posterior: el modelo base en safetensors puede servir como punto de partida para ajuste fino con LoRA o QLoRA, aunque la falta de licencia es un riesgo a considerar.
- Investigacion sobre merges de modelos: util para estudiar el efecto de la ponderacion 65-35 en el comportamiento del modelo resultante, comparandolo con los modelos padre.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece diez niveles de cuantizacion, lo que permite medir el impacto de la cuantizacion en la perplejidad y la calidad de generacion sobre un mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun tamano del archivo GGUF y overhead de contexto):
  - Q2_K (4,9 GB): ~6 GB de VRAM.
  - Q3_K_M (6,2 GB): ~7-8 GB de VRAM.
  - Q4_K_M (7,6 GB): ~9-10 GB de VRAM.
  - Q5_K_M (8,8 GB): ~10-11 GB de VRAM.
  - Q6_K (10,2 GB): ~12 GB de VRAM.
  - Q8_0 (13,1 GB): ~15 GB de VRAM.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para cuantos medios y altos; A100 o H100 para Q8_0 con contexto largo o despliegue concurrente.
- Cabe en GPU de consumo: si, desde Q2_K hasta Q6_K en GPUs de 8-12 GB; Q8_0 requiere 16 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF. El modelo base en safetensors puede servirse con vLLM o TGI si se dispone de VRAM suficiente (aproximadamente 25 GB en fp16).
- Latencia y throughput: no disponibles (no se han publicado mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Neona-Rocinante-12B-65-35 | 12,25 B | no disponible | no disponible | GGUF y safetensors en HF |
| Mistral-Nemo-12B | 12 B | 128K | Apache 2.0 | safetensors, GGUF |
| Gemma-2-9B | 9 B | 8K | Gemma Terms | safetensors, GGUF |
| Qwen2.5-14B | 14,7 B | 32K | Apache 2.0 (mayoria de variantes) | safetensors, GGUF |

La comparativa se ofrece como referencia de categoria (modelos densos de 9-15B), pero no se dispone de datos de rendimiento del modelo Neona-Rocinante que permitan una comparacion cuantitativa. Los modelos alternativos cuentan con licencias explicitas y benchmarks publicados, ventajas significativas frente a este merge.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; esto es un bloqueante para produccion.
- Ausencia total de benchmarks: no hay evidencia publicada de calidad, razonamiento o codigo.
- Modelo solo en ingles: no apto para aplicaciones en castellano u otros idiomas sin evaluacion previa.
- Contexto desconocido: no se puede planificar su uso en tareas que requieran ventanas largas.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; sin datos de alineacion (RLHF/DPO) no se puede estimar su magnitud.
- Origen del merge no documentado: se desconocen los modelos padre y el metodo de merge, lo que impide evaluar posibles sesgos heredados.
- Sin cuantos ponderados ni imatrix: la calidad de los cuantos pequenos (Q2_K, Q3_K_S) puede degradarse mas de lo habitual.
- Comunidad y soporte minimos: 0 descargas y 1 like en el momento de la consulta; no hay issues ni discusiones que aporten informacion adicional.
- Fecha de creacion futura (2026-12-12): dato anomalo que sugiere posible error en los metadatos del repositorio; conviene verificar la integridad del modelo antes de usarlo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Neona-Rocinante-12B-65-35-GGUF
- Modelo base: https://huggingface.co/wawawawawa231/Neona-Rocinante-12B-65-35
- Pagina de descargas del autor: https://hf.tst.eu/model#Neona-Rocinante-12B-65-35-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de perplejidad por cuantizacion (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Web de nethype GmbH: https://www.nethype.de/
