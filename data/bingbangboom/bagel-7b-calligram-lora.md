# bingbangboom/bagel-7b-calligram-lora

## Resumen

BAGEL-7B-MoT Calligram LoRA es un adaptador LoRA de bajo rango publicado por el usuario bingbangboom sobre el modelo multimodal ByteDance-Seed/BAGEL-7B-MoT, un transformer de mezcla (Mixture-of-Transformers) de 14.200 millones de parametros que combina expertos separados para comprension y generacion. El adaptador convierte un tema breve, por ejemplo "an owl in winter", en un caligrama: prosa en tipografia monoespaciada dispuesta de modo que el texto rellene la silueta del sujeto.

El flujo de trabajo combina las capacidades nativas de BAGEL para dibujar siluetas con un pequeno LoRA de 80,7 millones de parametros entrenables (0,57 % del total) aplicado exclusivamente a las proyecciones del experto de comprension (`und`). La generacion de imagen queda intacta: el adaptador nunca toca los parametros `*_moe_gen`, y una comprobacion en tiempo de carga lo garantiza.

El modelo resulta relevante como ejemplo de adaptacion creativa de un modelo multimodal grande mediante PEFT, con decodificacion restringida a nivel de fila y verificacion de siluetas mediante SigLIP. Su licencia Apache 2.0 y su tamano reducido (0,3 GB el repositorio del adaptador) lo hacen accesible para experimentacion, aunque su nicho es muy especifico: poesia concreta y escritura creativa en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre Mixture-of-Transformers (BAGEL-7B-MoT); expertos `und` y `moe_gen` separados en cada Qwen2MoTDecoderLayer |
| Parametros totales | 14.200 millones (modelo base); 80,7 millones entrenables en el adaptador (0,57 %) |
| Parametros activos | No aplica (no es MoE disperso en el sentido de activacion por token; el Mixture-of-Transformers separa expertos por modalidad) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors de precision completa) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA, adaptador sin fusionar) |

## Arquitectura y entrenamiento

El modelo base BAGEL-7B-MoT emplea una arquitectura Mixture-of-Transformers en la que cada capa decodificadora (Qwen2MoTDecoderLayer, 28 capas) mantiene proyecciones separadas para el experto de comprension (`und`) y el de generacion (`moe_gen`). El adaptador aplica LoRA unicamente sobre las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` del experto `und`, lo que suma 196 proyecciones adaptadas. Los parametros `*_moe_gen` no se adaptan en ningun caso; una expresion regular de destino no puede coincidir con ellos y la funcion `assert_no_moe_gen_lora` lo verifica en tiempo de carga.

La configuracion del LoRA es rango 32, alpha 64 y dropout 0,05. El adaptador se adjunta sin fusionar, y las etapas 1 y 2 del pipeline (seleccion del sujeto visual y generacion de siluetas) se ejecutan dentro de `disable_adapter()`, por lo que son numericamente equivalentes al BAGEL-7B-MoT original. La generacion de prosa se apoya en una decodificacion restringida (Decoder v1.5) con lookahead exacto por fila, final fijado y spans enmascarados por longitud. La seleccion de silueta usa SigLIP (`ViT-SO400M-14-SigLIP-384`) para puntuar de forma zero-shot cada candidato contra el sujeto y las etiquetas distractoras de `siglip_labels.json`. No se detallan en la informacion disponible el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de caligramas: convierte un tema breve en prosa monoespaciada que rellena la silueta del sujeto.
- Generacion de imagen delegada al modelo base: BAGEL dibuja las siluetas candidatas (30 pasos, 512x512) sin intervencion del adaptador.
- Planificacion de prosa: produce las lineas `ending:` y `beats:` que estructuran el poema antes de escribir cada fila.
- Escritura restringida por forma: genera una etiqueta de fila por cada fila del blueprint de silueta, respetando los spans de longitud.
- Razonamiento visual auxiliar: el modelo base selecciona el sujeto concreto y dibujable a partir del tema.
- Clasificacion zero-shot de siluetas: SigLIP puntua la recognoscibilidad de cada candidato frente al sujeto y a distractores.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad general; el pipeline interno tiene cuatro etapas fijas.
- Capacidades multilingues: limitadas al ingles.

## Casos de uso

- Generacion de poesia concreta automatizada: a partir de un tema como "an owl in winter", el pipeline produce un caligrama completo en formato monoespaciado listo para publicar en texto plano o en una web con fuente de ancho fijo.
- Prototipado de contenido creativo para editoriales: permite generar variantes de caligramas sobre un mismo tema cambiando la semilla de silueta (K candidatos), utiles para maquetacion de revistas o fanzines.
- Educacion y talleres de escritura creativa: sirve para demostrar de forma tangible la relacion entre forma y contenido en poesia concreta, con el blueprint de filas como material didactico.
- Generacion de arte ASCII y shape poetry: el formato de salida es directamente compatible con terminales, README y documentacion tecnica que use fuentes monoespaciadas.
- Investigacion en decodificacion restringida: el codigo de Decoder v1.5 (lookahead exacto, final fijado, spans enmascarados) es un caso de estudio aplicable a otras tareas de generacion con restricciones estructurales.
- Experimentacion con PEFT sobre modelos multimodales: el adaptador ilustra como aislar el experto de comprension de un Mixture-of-Transformers sin alterar el de generacion, reutilizable como plantilla para otros ajustes.
- Generacion de material promocional o de marca: caligramas tematicos para campanas, con la silueta como elemento visual y el texto como mensaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base BAGEL-7B-MoT ocupa aproximadamente 29 GB en el cache de Hugging Face; en precision completa (bf16) requiere del orden de 28-30 GB de VRAM, y el adaptador anade unos 0,3 GB.
- GPU recomendadas: A100 40 GB o H100 para ejecutar el pipeline completo sin cuantizacion; una RTX 4090 (24 GB) queda por debajo del requisito en bf16 y requeriria cuantizacion del modelo base, no documentada en la informacion disponible.
- Cabe en GPU de consumo: no de forma directa en bf16; se desconoce si existe una ruta de cuantizacion validada para el adaptador.
- Opciones de despliegue: el repositorio incluye un script `generate.py` que depende del codigo oficial de ByteDance-Seed/Bagel (commit a2fa77dd8caeefc41e6607ae0ec17408d3f4ee9) y de un fichero `requirements.txt`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BAGEL-7B-MoT Calligram LoRA | 80,7 M entrenables sobre 14,2 B | No disponible | LoRA de poesia concreta sobre BAGEL | Apache 2.0 | Hugging Face (65 descargas) |
| ByteDance-Seed/BAGEL-7B-MoT | 14,2 B | No disponible | Mixture-of-Transformers multimodal | Apache 2.0 (segun model card del base) | Hugging Face |
| Alternativas de poesia concreta o caligrama | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre otros adaptadores o modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Idioma: el adaptador solo declara soporte para ingles; la generacion de prosa en castellano no esta validada.
- Nicho muy estrecho: el modelo solo produce caligramas a partir de un tema; no es un generador de texto general ni un asistente conversacional.
- Dependencia del pipeline completo: requiere el modelo base BAGEL-7B-MoT (unos 29 GB) y el repositorio oficial de ByteDance en un commit concreto; no funciona como un modelo autonomo.
- Riesgo de alucinacion: la prosa generada puede desviarse del tema o producir siluetas poco reconocibles; el ranking SigLIP mitiga pero no elimina este riesgo.
- Restricciones de forma: la decodificacion restringida impone spans de longitud fija, lo que puede forzar frases poco naturales o cortes bruscos en palabras.
- Sin datos de benchmarks: no hay evaluacion cuantitativa publicada del adaptador.
- Advertencia de licencia: aunque el adaptador es Apache 2.0, el uso comercial depende tambien de la licencia y condiciones del modelo base BAGEL-7B-MoT.
- Baja adopcion: 65 descargas y 0 likes en el momento de la consulta, lo que limita la validacion por parte de la comunidad.
- Fecha de creacion futura en los metadatos (2026-12-03): conviene verificar la vigencia y el mantenimiento del repositorio antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bingbangboom/bagel-7b-calligram-lora
- Modelo base: https://huggingface.co/ByteDance-Seed/BAGEL-7B-MoT
- Repositorio oficial de BAGEL: https://github.com/ByteDance-Seed/Bagel
- Commit de referencia del codigo: a2fa77dd8caeefc41e6607ae0ec17408d3f4ee9f
