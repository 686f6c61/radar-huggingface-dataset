# dlaszlo/Qwen4-35B-A3B-pi-adapted-Strata

## Resumen

Qwen4-35B-A3B-pi-adapted-Strata es un empaquetado comunitario publicado por dlaszlo que adapta los pesos Q4_K_XL del modelo Pi-adapted de Qwen4 35B A3B al runtime Strata (fork con motor experimental para Qwen4, build `q4_lite`). No incorpora ningún entrenamiento adicional: se trata de una conversión de formato y de unión de artefactos para que el modelo funcione con decodificación especulativa y lectura de imágenes dentro de Strata.

El paquete separa el modelo de lenguaje en varios componentes: un tronco de 40 capas principales (`trunk40.gguf`, 1.021 tensores), una tabla de embeddings por capa independiente (`ple-Q5_0.gguf`), un pack de datos densos e índices de offsets (`pack/`), un tokenizador y dos opciones de decodificación especulativa (pesos MTP y un drafter externo DFlash2 en formato `dflash2-mix.pack`). Además incluye un proyector de imagen en BF16 (`mmproj-Qwen4-35B-A3B-BF16.gguf`) para la lectura de imágenes separada de Strata.

Es relevante porque muestra un patrón nuevo de distribución de modelos grandes en cuantizaciones de baja precisión: en lugar de un único GGUF monolítico, se reparte en tronco, tabla PLE, pack de conversión e índices de expertos, con verificación de integridad por SHA-256 y dependencia estricta entre ficheros (el índice de expertos usa offsets exactos del tronco). El repositorio ocupa 40,9 GB y acumula 1.220 descargas desde su publicación el 26 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas principales (40 según el tronco) y tabla de embeddings por capa (PLE); no disponible el detalle del MoE |
| Parametros totales | 20.480.458.752 (metadatos del Hub); el nombre comercial indica 35B-A3B |
| Parametros activos | No disponible en la información proporcionada (el nombre indica A3B, es decir, aproximadamente 3B activos) |
| Longitud de contexto | 262.144 tokens (`--max-context` recomendado en la guía de Strata) |
| Tipos de cuantizacion | Q4_K_XL (pesos base), Q5_0 (tabla PLE), BF16 (proyector de imagen) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (`trunk40.gguf`, `ple-Q5_0.gguf`, `mmproj-Qwen4-35B-A3B-BF16.gguf`), pack propio de Strata (`pack/`), `dflash2-mix.pack`, pesos MTP en `mtp-rt/` |

## Arquitectura y entrenamiento

La arquitectura es un transformer con 40 capas principales empaquetadas en `trunk40.gguf` (1.021 tensores) y una tabla de embeddings por capa (PLE) en un fichero separado `ple-Q5_0.gguf`, cuantizada en Q5_0. El modelo base es `netprojects/Qwen4-35B-A3B-pi-adapted-GGUF` y el nombre del release indica una configuración MoE con aproximadamente 3.000 millones de parámetros activos sobre un total nominal de 35.000 millones; el Hub reporta 20.480.458.752 parámetros en los pesos, discrepancia que no se explica en la información disponible. No hubo fine-tuning adicional: la model card indica explícitamente que la conversión solo reorganiza los pesos Q4_K_XL y añade artefactos de runtime.

Las innovaciones destacables son de despliegue, no de entrenamiento. Se incluyen dos mecanismos de decodificación especulativa: pesos de predicción multi-token (MTP) en `mtp-rt/` y un drafter externo opcional DFlash2 (`dflash2-mix.pack`, procedente del release Mix de BlackwellBoy, con familia `qwen4` y tap `block-input`). El pack `pack/` incluye datos densos, registros de conversión y offsets binarios dentro de ese tronco concreto, por lo que tronco y pack deben mantenerse juntos. La lectura de imágenes se realiza con un lector separado de Strata que combina `trunk40.gguf` con `mmproj-Qwen4-35B-A3B-BF16.gguf`.

## Capacidades

- Generación de texto en un contexto de hasta 262.144 tokens.
- Capacidades de razonamiento y ámbitos de conocimiento derivados del modelo Qwen4 base, sin detalle publicado en la información disponible.
- Procesamiento de imágenes mediante el proyector BF16 y el lector de imagen separado de Strata.
- Decodificación especulativa con dos opciones alternativas: MTP nativo o drafter externo DFlash2 (seleccionando una única modalidad a la vez).
- Integración con el harness/adaptador "pi" del modelo base (tags `pi` y `harness-adapter`), sin documentación adicional disponible.
- Vocabulario, merges y plantilla de chat incluidos en `pack/tokenizer/`.
- Soporte de tool calling y de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento explícito (etiquetas think): no disponible.

## Casos de uso

- Generación de texto sobre documentos de gran extensión: con 262.144 tokens de contexto, el tronco permite ingerir libros técnicos, expedientes completos o repositorios enteros y hacer preguntas sobre ellos sin troceado previo.
- Asistentes con lectura de imágenes: combinando `trunk40.gguf` con `mmproj-Qwen4-35B-A3B-BF16.gguf`, Strata puede describir capturas de pantalla, diagramas de arquitectura o gráficos en un flujo conversacional.
- Servidor de inferencia local con decodificación especulativa: activando MTP (`mtp-rt/`) o el drafter DFlash2 (`dflash2-mix.pack`) en un perfil de servidor Strata se reduce la latencia de generación token a token en hardware con memoria limitada.
- Investigación sobre empaquetados eficientes: el diseño tronco + pack + tabla PLE + índice de offsets sirve de referencia para estudiar conversiones que permiten cargar un MoE de gran tamaño en cuantización Q4_Q_XL con verificación SHA-256.
- Evaluación comparativa de cuantizaciones: al existir un GGUF monolítico equivalente para llama.cpp (`netprojects/Qwen4-35B-A3B-pi-adapted-GGUF`), se puede comparar rendimiento y calidad entre el formato monolítico y el empaquetado para Strata.
- Entornos con restricciones de memoria: el reparto en ficheros separados (PLE en Q5_0, proyector BF16 opcional) permite cargar solo lo necesario según si se usa visión o no.
- Despliegue on-premise de un MoE de bajo coste activo: un modelo con 3B activos y licencia Apache-2.0 encaja en estaciones de trabajo sin GPU de centro de datos, siempre que se use el runtime Strata con motor experimental Qwen4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño de descarga completo: 40,9 GB, repartidos entre tronco, PLE, pack, pesos MTP, drafter DFlash2 y proyector de imagen.
- VRAM estimada para inferencia: no disponible de forma explícita; la model card indica que los requisitos dependen de los ajustes de runtime seleccionados y no ofrece cifras.
- GPU recomendadas: no disponibles en la información proporcionada; sí se menciona que los pesos del drafter Mix provienen de un release destinado a hardware Blackwell.
- Viabilidad en GPU de consumo: no confirmada en la información disponible; por cuantización Q4_K_XL del tronco y peso total del paquete de 40,9 GB, cabe esperar necesidad de GPU con al menos 24-32 GB si se carga el conjunto completo, pero es una estimación no verificada.
- Opciones de despliegue: runtime Strata (fork `dlaszlo/strata` con motor experimental Qwen4 y build `q4_lite`); para un único fichero compatible con llama.cpp debe usarse el release GGUF original.
- Latencia y throughput: no disponibles más allá de la reducción esperada por decodificación especulativa (MTP o DFlash2), sin cifras publicadas.
- Verificación obligatoria de integridad: `sha256sum -c SHA256SUMS` antes de arrancar.

## Comparativa con modelos similares

| Aspecto | Qwen4-35B-A3B-pi-adapted-Strata | Qwen4-35B-A3B-pi-adapted-GGUF (netprojects) | Mix DF2 (BlackwellBoy) |
|---|---|---|---|
| Rol | Paquete para runtime Strata | GGUF monolítico para llama.cpp | Drafter externo DFlash2 |
| Parámetros | 20.480.458.752 según Hub; 35B-A3B nominal | No disponible | No disponible |
| Contexto | 262.144 | No disponible | No aplica |
| Cuantización | Q4_K_XL, Q5_0, BF16 | GGUF | No disponible |
| Licencia | Apache-2.0 | No disponible | No disponible |
| Disponibilidad | Hugging Face, 1.220 descargas | Hugging Face | Hugging Face |

No se dispone de datos comparativos de rendimiento entre alternativas en la información proporcionada.

## Limitaciones y advertencias

- Dependencia estricta del fork de Strata `dlaszlo/strata` con motor experimental Qwen4 y build `q4_lite`: no es utilizable directamente en llama.cpp ni en otros servidores GGUF genéricos.
- El pack y el tronco deben mantenerse juntos; los offsets del índice de expertos están calculados sobre `trunk40.gguf` concreto y no son portables.
- Se deben elegir una única modalidad de decodificación especulativa a la vez (MTP o DFlash2); activar ambas no está soportado según la configuración documentada.
- La model card advierte de que la guía de perfil de servidor Qwen4 referenciada usa un release distinto del modelo, lo que puede inducir a error en la configuración.
- El packer escribe una etiqueta fuente genérica RadixArk en la cabecera DF2P aunque los pesos provienen del release Mix de BlackwellBoy, riesgo de confusión al auditar la procedencia.
- No hay información sobre idiomas soportados, sesgos, riesgo de alucinación ni evidencia de benchmarks para esta conversión concreta.
- La conversión no añade entrenamiento: cualquier degradación por cuantización Q4_K_XL y Q5_0 es la del modelo base.
- La discrepancia entre el nombre comercial (35B) y los parámetros reportados en el Hub (20,48B) no está explicada.
- Licencia Apache-2.0 permite uso comercial sin restricciones adicionales según la metadata, pero no hay NOTICE de terceros verificado en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dlaszlo/Qwen4-35B-A3B-pi-adapted-Strata
- Modelo base GGUF: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-GGUF
- Fuente GGUF (revisión concreta): https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-GGUF/tree/598585f1ad941e533b17232e47d228a14cb92a7b
- Drafter Mix DFlash2 (BlackwellBoy): https://huggingface.co/BlackwellBoy/Qwen4-35B-A3B-Mix-DFlash2/tree/0ca5ccef413f7f54aa7fd8826435f47b4990c2d1
- Fork de Strata: https://github.com/dlaszlo/strata
- Perfil de servidor Qwen4 en Strata: https://dlaszlo.github.io/localllm/setup/server/qwen4/
