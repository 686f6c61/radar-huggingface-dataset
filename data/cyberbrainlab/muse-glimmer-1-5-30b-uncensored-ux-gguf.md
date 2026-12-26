# CyberBrainLab/Muse-Glimmer-1.5-30B-Uncensored-UX-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-UX-GGUF es una recopilacion de cuantizaciones GGUF de dos niveles publicada por CyberBrainLab sobre el modelo zaakirio/Muse-Glimmer-1.5-30B-Uncensored, que a su vez deriva de meta-models/Muse-Glimmer-1.5-30B. El objetivo del repositorio es ofrecer variantes optimizadas para entornos con 48 GB de VRAM (UX-Q8_K_XL, 32,3 GB) y 32 GB de VRAM (UZ-Q4_K_XL, 19,1 GB), huecos de memoria para los que el autor consideraba que habia pocas opciones disponibles.

El modelo base cuenta con 27.854.794.240 parametros (unos 27,9 mil millones) y una arquitectura de 52 capas segun el reparto de tensores documentado. La uncensoring (eliminacion de salvaguardas) la realizo zaakirio mediante la herramienta Heretic; CyberBrainLab solo ha efectuado la cuantizacion con llama.cpp. Los pesos estan pensados para uso conversacional y de programacion, con soporte de entrada de imagen mediante un proyector multimodal mmproj y decodificacion especulativa mediante un borrador DFlash, ambos distribuidos por separado.

Su relevancia actual radica en que demuestra cuantizaciones de precision mixta (BF16 en embeddings, output y atencion K/V; Q8_0 en el resto en la variante Q8) con una fidelidad medida frente al BF16 del 99,19 % de acuerdo Top-1 y una divergencia KL media de 0,00078, datos poco frecuentes en repositorios GGUF comunitarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (52 capas segun el reparto de tensores; detalles internos no disponibles) |
| Parametros totales | 27.854.794.240 (~27,9 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible; el autor reporta funcionamiento hasta 96K con KV cache Q5 en una RTX 3090 Ti con UZ-Q4_K_XL |
| Tipos de cuantizacion | UX-Q8_K_XL (BF16 en token_embd, output, attn_k y attn_v; Q8_0 en el resto; normas F32, sin imatrix); UZ-Q4_K_XL (token_embd, output y attn_k/v en Q8_0; attn_q, attn_output, attn_gate en Q6_K; ffn_down en Q5_K; ffn_gate y ffn_up en Q4_K; normas F32; con imatrix) |
| Idiomas soportados | Ingles (en) y japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer de aproximadamente 27,9 mil millones de parametros distribuidos en 52 capas, con tensores de atencion separados para K y V (attn_k, attn_v) y compuertas de atencion (attn_gate), ademas de modulos feed-forward con ffn_gate, ffn_up y ffn_down. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre si el modelo base empleo tecnicas de alineacion como RLHF, DPO o similares.

Las innovaciones documentadas son de caracter operativo y de cuantizacion. Por un lado, el repositorio define un reparto de precisión mixta propio (UZ-Q4_K_XL) que mantiene en Q8_0 los tensores mas sensibles (embeddings, output, atencion K/V) mientras baja a Q4_K las compuertas y proyecciones del feed-forward. Por otro, la model card recomienda acompanarlo con dos artefactos externos: un proyector multimodal mmproj en Q8_0 de Unsloth (2,06 GB) y un borrador DFlash en INT4-Q4_K de Meta (1,88 GB) para decodificacion especulativa. La uncensoring se realizo en el modelo base de zaakirio con Heretic.

## Capacidades

- Generacion de texto conversacional en ingles.
- Programacion y generacion de codigo, que el autor senala como el uso principal previsto.
- Japonés: soportado oficialmente en metadatos, aunque el propio autor lo califica como debil.
- Entrada de imagen mediante el proyector multimodal mmproj (archivo externo de Unsloth, 2,06 GB).
- Generacion acelerada mediante decodificacion especulativa con el borrador DFlash (archivo externo de Meta, 1,88 GB).
- Conversaciones multi-turno con contexto largo (hasta 96K reportado en configuracion con KV cache Q5).
- Comportamiento sin salvaguardas de seguridad restrictivas por la uncensoring aplicada con Heretic.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte explicito de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Desarrollo asistido de codigo en estacion local: con UZ-Q4_K_XL (19,1 GB) cabe en una GPU de 24 GB como la RTX 3090 Ti, y el autor confirma funcionamiento hasta 96K de contexto con KV cache Q5, lo que permite tener a la vista varios ficheros del proyecto en una sola sesion.
- Programacion en entornos de doble GPU de 24 GB: la variante UX-Q8_K_XL (32,3 GB) esta calibrada para 48 GB de VRAM (2 x 24 GB), probada en una pareja RTX 3090 Ti + RTX 3090, con una fidelidad del 99,19 % de acuerdo Top-1 respecto al BF16, lo que multiplica el atractivo para quienes quieren cuasi-BF16 en hardware consumer.
- Generacion de codigo acelerada con decodificacion especulativa: anadiendo el borrador DFlash de Meta (1,88 GB) se reduce la latencia por token en bucles de autocompletado largos, sin cambios en la calidad porque el especulador solo verifica con el modelo principal.
- Analisis de capturas y diagramas de sistemas: junto con el proyector mmproj Q8_0 de Unsloth (2,06 GB) el modelo acepta imagenes, lo que sirve para describir diagramas de arquitectura, leer errores en capturas o transcribir fragmentos de pantalla.
- Asistencia de programacion con un modelo sin capas de rechazo: para equipos que necesitan generar contenido sobre vulnerabilidades, exploits de laboratorio o pruebas de seguridad, la variante uncensored reduce las negativas; se recomienda en entornos controlados.
- Investigacion sobre cuantizacion de precision mixta: el repositorio publica metricas de acuerdo Top-1 y KLD medio frente al BF16 (UX-Q8: 99,19 % y 0,00078; UZ-Q4: 97,16 % y 0,00868; comparativa Q4_K_M con imatrix: 96,17 % y 0,01490), lo que convierte estos GGUF en referencia practica para reproducir estudios de degradacion de cuantizacion.
- Despliegue en servidor de inferencia local sobre llama.cpp: los ficheros GGUF son directamente consumibles por llama.cpp, con las ventajas de despliegue estándar de ese ecosistema (soporte de offload de capas, gestion de KV cache, servidor HTTP).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

Si se publican mediciones de fidelidad de la cuantizacion frente al modelo BF16, segun la model card:

| Variante | Acuerdo Top-1 | KLD medio |
|---|---|---|
| UX-Q8_K_XL | 99,19 % | 0,00078 |
| UZ-Q4_K_XL | 97,16 % | 0,00868 |
| Q4_K_M con imatrix (referencia, no incluida) | 96,17 % | 0,01490 |

Estas cifras se miden sobre un unico texto reservado y privado, y el autor advierte expresamente de que no suponen una afirmacion de mejor calidad frente a otras cuantizaciones.

## Requisitos de hardware

- VRAM estimada: 32,3 GB para UX-Q8_K_XL y 19,1 GB para UZ-Q4_K_XL, mas la cache KV.
- Configuracion completa: unos 36,2 GB con UX-Q8 y unos 23,0 GB con UZ-Q4 si se anaden el mmproj Q8_0 (2,06 GB) y el borrador DFlash INT4-Q4_K (1,88 GB).
- GPU recomendadas: 48 GB (por ejemplo 2 x 24 GB, probado en RTX 3090 Ti + RTX 3090) para UX-Q8_K_XL; 32 GB para UZ-Q4_K_XL segun el autor (no probado en una tarjeta real de 32 GB).
- Entorno consumer de 24 GB: UZ-Q4_K_XL funciona en una unica RTX 3090 Ti con el conjunto completo hasta 96K de contexto usando KV cache Q5; la variante Q8 no cabe.
- Opciones de despliegue: llama.cpp (la model card indica que la cuantizacion se hizo con llama.cpp); el repositorio incluye la tag endpoints_compatible, lo que permite servir el modelo con backends compatibles con la API de endpoints de Hugging Face. No se citan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles numericamente. El borrador DFlash existe precisamente para acelerar la generacion por decodificacion especulativa, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Puntos fuertes | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CyberBrainLab/Muse-Glimmer-1.5-30B-Uncensored-UX-GGUF (este) | ~27,9 B | Hasta 96K reportado en UZ-Q4 con KV Q5 | Doble variante Q8/Q4 calibrada para 32 y 48 GB | Apache 2.0 | GGUF en Hugging Face |
| zaakirio/Muse-Glimmer-1.5-30B-Uncensored | No disponible | No disponible | Modelo padre, sin cuantizar | Apache 2.0 (segun metadatos del repo) | Pesos originales en HF |
| meta-models/Muse-Glimmer-1.5-30B | No disponible | No disponible | Modelo oficial base | Apache 2.0 (license_link en model card) | HF |
| unsloth/Muse-Glimmer-1.5-30B-GGUF | No disponible | No disponible | Cuantizaciones UD-Q8_K_XL y proyector mmproj | Apache 2.0 | GGUF en HF |
| Q4_K_M con imatrix (variante generica, referencia del autor) | ~27,9 B | No disponible | Menor acuerdo Top-1 (96,17 %) y mayor KLD (0,01490) segun el autor | N/A | No incluida en el repo |

No se dispone de datos para comparar con modelos de la misma categoria ajenos a esta familia.

## Limitaciones y advertencias

- El autor califica el japones como debil: aunque los metadatos declaran soporte de en y ja, no se recomienda para produccion en japones.
- El contenido generado carece de salvaguardas: la uncensoring se realizo con Heretic, y el autor advierte expresamente de que el usuario es responsable del uso.
- Riesgo de alucinacion: no se ha publicado ninguna evaluacion al respecto; la ausencia de benchmarks tambien impide cuantificar el rendimiento real en codigo o matematicas.
- Las metricas de fidelidad de cuantizacion se obtuvieron sobre un unico texto privado, por lo que la extrapolacion a otros dominios es arriesgada.
- Contexto: 96K se reporto en una configuracion concreta (UZ-Q4_K_XL, una RTX 3090 Ti, KV cache Q5); el contexto maximo oficial no esta documentado.
- Licencia: Apache 2.0, permisiva y valida para uso comercial, aunque la model card enlaza la licencia del modelo base de Meta y los autores declaran no estar afiliados a Unsloth, Meta ni zaakirio.
- La variante UZ-Q4_K_XL no se probo en una GPU real de 32 GB: las necesidades de memoria son estimacion del autor.
- El repositorio ocupa 51,4 GB en total, ya que agrupa ambas variantes; hay que descargar solo el fichero necesario.
- El proyector multimodal (mmproj) y el borrador de decodificacion especulativa (DFlash) no estan incluidos; deben descargarse de sus repositorios respectivos.
- El modelo base no documenta detalles de entrenamiento ni de alineacion, lo que dificulta evaluar sesgos sistemicos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/CyberBrainLab/Muse-Glimmer-1.5-30B-Uncensored-UX-GGUF
- Modelo base no censurado: https://huggingface.co/zaakirio/Muse-Glimmer-1.5-30B-Uncensored
- Modelo base original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio GGUF de Unsloth (incluye mmproj Q8_0): https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Repositorio GGUF oficial con borrador DFlash: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Referencia de reparto tensor-type para 1.0: https://huggingface.co/unsloth/Muse-Glimmer-30B-GGUF
- Licencia del modelo base enlazada: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/LICENSE
