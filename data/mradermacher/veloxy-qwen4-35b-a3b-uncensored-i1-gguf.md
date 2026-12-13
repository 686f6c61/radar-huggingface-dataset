# mradermacher/Veloxy-Qwen4-35B-A3B-Uncensored-i1-GGUF

## Resumen

Veloxy-Qwen4-35B-A3B-Uncensored-i1-GGUF es una cuantizacion en formato GGUF del modelo Veloxy-Qwen4-35B-A3B-Uncensored, publicada por el usuario mradermacher. Se trata de una version "uncensored" (sin los filtros de rechazo habituales) construida sobre una base de la familia Qwen, con una arquitectura de mezcla de expertos (MoE) segun indica el sufijo A3B, que sugiere aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token. El repositorio de cuantizacion declara 56.376.690.560 parametros totales en safetensors, un dato que no concuerda con el nombre del modelo y que conviene tratar con cautela.

La relevancia de esta ficha es principalmente practica: se trata de un paquete listo para desplegar con llama.cpp u Ollama en hardware de consumo, con un conjunto amplio de cuantizaciones que van desde IQ1_S hasta Q6_K. Al ser una cuantizacion derivada, hereda las capacidades del modelo original, pero tambien sus limitaciones y los riesgos propios de un modelo sin censura.

La informacion disponible es escasa: no hay model card detallada, ni benchmarks, ni licencia declarada, ni idiomas especificados. Esta ficha documenta lo que se puede verificar y marca explicitamente como "no disponible" todo lo que no consta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), segun el sufijo A3B del nombre; detalles no disponibles |
| Parametros totales | 56.376.690.560 (safetensors declarados); el nombre indica 35B, discrepancia sin resolver |
| Parametros activos | Aproximadamente 3B (inferido del sufijo A3B); no confirmado |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ3_M, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL (small), Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); origen en safetensors |

## Arquitectura y entrenamiento

El modelo base es Veloxy-Qwen4-35B-A3B-Uncensored, publicado por el usuario zveloxy. El nombre sugiere una arquitectura de mezcla de expertos con unos 35.000 millones de parametros totales y alrededor de 3.000 millones activos por token, un patron habitual en la familia Qwen MoE. No obstante, el repositorio de cuantizacion declara 56.376.690.560 parametros en safetensors, cifra que no encaja con el nombre y que podria deberse a un error de metadatos o a un modelo distinto del que sugiere la nomenclatura.

Las cuantizaciones se han generado con el metodo i1 de mradermacher, que emplea una matriz de importancia (imatrix) calculada a partir de un corpus de calibracion para reducir el error de cuantizacion en las capas mas sensibles. El repositorio incluye la etiqueta "nicoboss" en los metadatos, lo que apunta a que la calibracion se ha hecho con el dataset de nicoboss, habitual en este tipo de publicaciones. No consta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto conversacional: la etiqueta "conversational" del repositorio indica un ajuste orientado a dialogo.
- Modo sin censura: el modelo original se presenta como "uncensored", por lo que no aplica los filtros de rechazo tipicos de los modelos alineados.
- Razonamiento y codigo: capacidades esperables en un modelo de la familia Qwen, aunque no confirmadas por la informacion disponible.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; los idiomas no estan declarados.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M e IQ4_XS permiten ejecutar el modelo en GPUs de consumo con 24 GB de VRAM, lo que facilita prototipado sin infraestructura en la nube.
- Experimentacion con modelos sin censura: util para investigacion sobre comportamiento de modelos sin alineacion, analisis de sesgos o estudios de seguridad, siempre en entornos controlados.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o contenido que los modelos alineados suelen rechazar, con la advertencia de revisar el output antes de publicarlo.
- Chat conversacional multi-turno: la etiqueta "conversational" sugiere un ajuste para dialogo; adecuado para asistentes personales o bots internos.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece mas de veinte variantes, lo que permite medir el impacto de la cuantizacion en calidad y velocidad sobre el mismo modelo base.
- Fine-tuning posterior: las versiones Q6_K y Q5_K_M conservan mas fidelidad al modelo original y pueden servir como punto de partida para ajustes ligeros con LoRA.
- Pruebas de red teaming: al no tener filtros, es un candidato para evaluar la robustez de sistemas de moderacion que lo usen como generador adversarial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende de la cuantizacion. IQ1_S e IQ1_M rondarian los 8-10 GB; Q2_K, unos 12-14 GB; Q4_K_M, unos 20-22 GB; Q6_K, unos 28-30 GB. Estimaciones orientativas a partir del tamano del repo (54,1 GB para el conjunto completo) y del numero de parametros declarado.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M e inferiores; RTX 3090 o 4080 para Q4_K_S; A100 40 GB o H100 para Q6_K y Q5_K_M.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB o mas con cuantizaciones bajas (IQ2, Q2_K, IQ3); en 24 GB con Q4_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y servidores compatibles con la API de OpenAI (la etiqueta "endpoints_compatible" lo sugiere).
- Latencia y throughput: no disponibles; dependen del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Veloxy-Qwen4-35B-A3B-Uncensored-i1-GGUF | 35B (MoE, ~3B activos) | no disponible | no disponible | GGUF | Modelo sin censura, cuantizaciones i1 con imatrix |
| Qwen2.5-32B-Instruct | 32B densos | 128K | Apache 2.0 | safetensors, GGUF | Referencia de la familia Qwen, alineado y con benchmarks publicos |
| Mixtral 8x7B Instruct | 46,7B (MoE, ~12,9B activos) | 32K | Apache 2.0 | safetensors, GGUF | MoE con licencia permisiva y amplia comunidad |
| Llama 3.1 70B Instruct | 70B densos | 128K | Llama 3.1 Community | safetensors, GGUF | Mayor calidad general, pero requiere mucha mas VRAM |

La comparativa es orientativa: no hay datos de rendimiento del modelo Veloxy que permitan una comparacion cuantitativa. Los modelos alternativos se incluyen por categoria y tamano, no por resultados medidos.

## Limitaciones y advertencias

- Sesgos conocidos: al ser un modelo "uncensored", es probable que reproduzca sesgos y contenido toxico sin filtros; no se han publicado evaluaciones al respecto.
- Riesgo de alucinacion: sin benchmarks ni evaluaciones, no se puede acotar; los modelos sin alineacion suelen ser mas propensos a afirmaciones no verificadas.
- Limitaciones de contexto e idioma: no se declaran la ventana de contexto ni los idiomas soportados, lo que impide garantizar su comportamiento fuera del ingles.
- Restricciones de licencia: la licencia no esta disponible, por lo que no se puede confirmar el uso comercial; conviene contactar con el autor antes de desplegarlo en produccion.
- Discrepancia de parametros: el nombre indica 35B y los metadatos declaran 56,4B; verificar el modelo base antes de dimensionar el hardware.
- Repositorio sin traccion: cero descargas y cero likes en el momento de la consulta, sin validacion de la comunidad.
- Contenido sin moderacion: no apto para aplicaciones de cara al publico sin una capa de moderacion externa.

## Enlaces

- Repositorio de cuantizacion: https://huggingface.co/mradermacher/Veloxy-Qwen4-35B-A3B-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/zveloxy/Veloxy-Qwen4-35B-A3B-Uncensored
- Perfil del autor de las cuantizaciones: https://huggingface.co/mradermacher
