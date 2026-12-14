# Lucasgitguy-co/LvW-Music-RT

## Resumen

LvW-Music-RT es un adaptador LoRA publicado por Lucasgitguy-co sobre el modelo base google/magenta-realtime-3 (2.3B parámetros), orientado a la generación de acompañamiento musical en tiempo real a partir de una pista de voz. El adaptador enseña al modelo base a producir batería, bajo y otras partes instrumentales sincronizadas con un cantante, y se distribuye empaquetado en tres cuantizaciones (q4, q8, f16) junto con el adaptador LoRA aislado en safetensors.

El modelo está pensado para el runtime Music-M.rs (implementación en Rust), donde la variante q4 se ejecuta en vivo en un MacBook Air M4 con un RTF de 0.87 (34.7 ms por frame de 40 ms). Es relevante porque demuestra un flujo completo de acompañamiento en tiempo real en hardware de consumo, aunque su propia puerta de calidad de publicación quedó en estado FAILED: mejora la adherencia al cantante (cross-entropy de 5.151 a 4.320) pero empeora el seguimiento de estilo por prompt de texto (0.235 frente a 0.286 del base).

El repositorio ocupa 9.7 GB e incluye pesos fusionados, el códec SpectroStream y el modelo de estilo MusicCoCa de Google, además de muestras de audio y los ficheros de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base google/magenta-realtime-3) con adaptador LoRA de rango 32 sobre 52 capas feed-forward |
| Parametros totales | 2.3B (modelo base); adaptador LoRA: 16.4M |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4 (1.3 GB), q8 (2.3 GB), f16 (4.3 GB); el q4 usa decodificador de profundidad y embeddings en 8 bits |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors (pesos fusionados y adaptador), tflite (tag), MLX (tag) |

## Arquitectura y entrenamiento

El modelo parte de google/magenta-realtime-3, un transformer de 2.3B parámetros para generación musical en tiempo real que opera sobre tokens de audio de SpectroStream. Sobre él se entrena un LoRA de rango 32 aplicado a 52 capas feed-forward, con 16.4M parámetros entrenables. El adaptador se fusiona en los pesos distribuidos en q4, q8 y f16, y también se publica por separado en `adapter.safetensors` (66 MB) para cargar con `tools/lora.py` y `merge.py` del repositorio de GitHub.

Los datos de entrenamiento son 314 canciones de Jamendo con licencia CC BY (2.0 a 3.0), seleccionadas con metadatos de JamendoMaxCaps, con un máximo de 2 canciones por artista y 40 artistas reservados. Demucs (htdemucs) separó las pistas en stems y conservó los 40 s con más canto; de 1171 descargas, 314 tuvieron material suficiente. Finalmente se entrenó con 299 canciones y se reservaron 15 para evaluación. Cada canción aporta tokens de SpectroStream para la voz, para batería+bajo+otros y para una parte adicional. El fichero `imatrix.safetensors` (2 MB) contiene la importancia de entrada usada para redondear la cuantización q4 a partir de una voz de Jamendo reservada.

## Capacidades

- Generación de acompañamiento instrumental (batería, bajo y otras partes) condicionada por una pista de voz, en modo audio-to-audio.
- Selección de rol mediante el parámetro `--role`: `bass`, `drums`, `other` o combinaciones.
- Generación en tiempo real con latencia compatible con interpretación en vivo (RTF 0.87 en q4 sobre M4).
- Integración con el runtime Music-M.rs (Rust) y con el flujo `play.py` para canciones completas.
- Compatibilidad con prompts de estilo por texto a través de MusicCoCa, aunque con rendimiento degradado respecto al base.
- Emparejamiento con LvW-Music-f4 para flujos de canción completa con voz y letra.
- No dispone de capacidades de texto, visión, tool calling ni razonamiento multi-paso.

## Casos de uso

- Acompañamiento en vivo para cantantes solistas: el modelo recibe la voz del intérprete y genera batería, bajo y armonía en tiempo real con 34.7 ms por frame de 40 ms en un MacBook Air M4, lo que permite tocar en directo sin banda.
- Maquetas rápidas de canciones: a partir de una pista vocal grabada se genera una base instrumental completa eligiendo `--role bass+drums+other`, útil para compositores que quieren escuchar su idea con arreglos antes de grabar.
- Flujo completo de composición con LvW-Music-f4: f4 genera una canción con voz y letra, `play.py` separa la voz y LvW-Music-RT produce una banda nueva encima, lo que permite iterar arreglos sin volver a generar la voz.
- Práctica musical y karaoke: el modelo sigue la voz del usuario y aporta acompañamiento adaptado, útil en aplicaciones educativas donde el alumno canta y necesita una base que responda a su interpretación.
- Investigación en generación musical condicionada: el repositorio incluye `gate.json`, `CREDITS.csv` y scripts de entrenamiento, lo que facilita reproducir y extender el ajuste fino con LoRA sobre Magenta RealTime 3.
- Prototipado en hardware de consumo: la cuantización q4 (1.3 GB) cabe en portátiles Apple Silicon y permite desplegar demostraciones locales sin GPU dedicada, con el runtime Rust Music-M.rs.
- Evaluación de adaptadores LoRA musicales: el conjunto de métricas G1/G2/G3 sobre Jamendo reservado sirve como referencia para comparar futuros adaptadores con el mismo protocolo.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Check | Base | LvW-Music-RT | Umbral | Resultado |
|---|---:|---:|---|---|
| G1 ajuste: cross-entropy de la banda real dada la voz | 5.151 | 4.320 (−16%) | ≤ 90% del base | pasa |
| G2 acompañamiento: similitud MusicCoCa con la banda real, sin estilo, 12 clips de 20 s | 0.160 | 0.198 | ≥ base | pasa (7 de 12 clips mejores) |
| G3 solo texto: similitud MusicCoCa de 10 s con su prompt, 3 prompts | 0.286 | 0.235 | ≥ base − 0.03 | falla |

Evaluación adicional en Music-M.rs (no incluida en la puerta, mismos prompts y semilla que la model card de Music-M.rs):

| Prompt | Base q4 | LvW-Music-RT q4 | LvW-Music-RT f16 |
|---|---:|---:|---:|
| funky bass and drums | 0.386 | 0.112 | 0.085 |
| ambient piano | 0.217 | 0.129 | 0.297 |
| heavy metal guitar | 0.302 | 0.230 | 0.262 |

Con el estilo propio de la canción, el adaptador obtiene 0.287 frente a 0.524 del base, peor en los 6 clips probados (dato reportado, no sujeto a puerta). La velocidad es idéntica al base: q4 tarda 34.7 ms por frame de 40 ms de extremo a extremo en el M4 (RTF 0.87). La puerta de publicación quedó en FAILED (2 de 3 checks superados).

## Requisitos de hardware

- VRAM estimada: q4 1.3 GB de pesos, q8 2.3 GB, f16 4.3 GB; hay que sumar el códec SpectroStream y MusicCoCa (1.0 GB en total).
- GPU recomendadas: no se especifican; el autor valida ejecución en MacBook Air M4 con Apple Silicon (MLX/Rust).
- Cabe en GPU de consumo: sí en cuantización q4 y q8 en tarjetas con 4-8 GB de VRAM, aunque no hay datos publicados de rendimiento en esas plataformas.
- Opciones de despliegue: runtime Music-M.rs (`cargo install --git https://github.com/Gitguy268/Music-M.rs music-m`), con descarga vía `hf download`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 34.7 ms por frame de 40 ms (RTF 0.87) en q4 sobre M4; resto de configuraciones no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LvW-Music-RT | 2.3B base + 16.4M LoRA | no disponible | G1 4.320, G2 0.198, G3 0.235 (puerta FAILED) | CC BY 4.0 | Hugging Face, runtime Music-M.rs |
| google/magenta-realtime-3 (base) | 2.3B | no disponible | G1 5.151, G2 0.160, G3 0.286 | no disponible | Hugging Face |
| LvW-Music-f4 | no disponible | no disponible | no disponible | no disponible | Hugging Face (genera canción con voz) |

El adaptador mejora la adherencia al cantante respecto al base (G1 y G2) pero empeora el seguimiento de prompts de texto (G3 y tabla de Music-M.rs). Para control de estilo se recomienda el base; para acompañar voz sin prompt, este adaptador.

## Limitaciones y advertencias

- La puerta de publicación falló (2 de 3 checks): el seguimiento de estilo por texto empeora respecto al base, con 0.287 frente a 0.524 cuando se da el estilo de la canción.
- Uso previsto sin prompt de estilo; con prompt los resultados son peores que el modelo base.
- Entrenado con solo 299 canciones de Jamendo (CC BY), lo que limita la diversidad de géneros y artistas; 40 artistas quedaron fuera del entrenamiento.
- El fichero de muestra `play-f4-band.wav` contiene salida de ACE Music v1 Flash bajo sus propios términos, no CC BY 4.0.
- La licencia CC BY 4.0 del adaptador no cubre necesariamente los términos del modelo base google/magenta-realtime-3, que no se detallan en la información disponible.
- No hay datos de idiomas, contexto ni benchmarks estándar (MMLU, HumanEval, etc.), al ser un modelo de audio.
- Riesgo de artefactos o desajuste rítmico en voces fuera de la distribución de entrenamiento; el autor recomienda leer `gate.json` antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Lucasgitguy-co/LvW-Music-RT
- Modelo base: https://huggingface.co/google/magenta-realtime-3
- Runtime Music-M.rs: https://github.com/Gitguy268/Music-M.rs
- Repositorio de código y entrenamiento: https://github.com/Gitguy268/lvw-music-rt
- Modelo complementario LvW-Music-f4: https://huggingface.co/Lucasgitguy-co/LvW-Music-f4
- Pesos base Music-M.rs: https://huggingface.co/Lucasgitguy-co/Music-M.rs
- Dataset JamendoMaxCaps: https://huggingface.co/datasets/amaai-lab/JamendoMaxCaps
- Muestra Jamendo 1650007: https://www.jamendo.com/track/1650007
- Muestra Jamendo 325391: https://www.jamendo.com/track/325391
