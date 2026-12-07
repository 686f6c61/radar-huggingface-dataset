# Muesli-HQ/cohere-transcribe-2.0-mlx-8bit

## Resumen

Cohere Transcribe 2.0 es un modelo de reconocimiento automatico del habla (ASR) desarrollado por Cohere Labs, distribuido bajo licencia Apache 2.0. La version aqui descrita es una exportacion cuantizada a 8 bits en formato MLX realizada por Muesli-HQ, pensada para inferencia nativa en Apple Silicon mediante el framework MLX y la aplicacion Muesli. El modelo resuelve el problema de transcripcion de audio a texto con marcas de tiempo a nivel de palabra en 14 idiomas, con deteccion automatica de idioma.

Arquitectura basada en un encoder FastConformer de 48 capas (dimension 1280) y un decoder GQA de 8 capas (dimension 1024), con un total de 2.147.023.223 parametros. Incluye cabezas auxiliares para marcas de tiempo: una cabeza CTC y una cabeza de fronteras de palabra a 10 ms de resolucion. El repo ocupa aproximadamente 2,3 GB en safetensors.

La relevancia de esta version concreta radica en que permite ejecutar un modelo ASR de 2B parametros en hardware Apple Silicon con una perdida de calidad minima: el autor reporta un 0,06 % de CER frente al modelo original en BF16 en los 14 idiomas, con 25 de 28 coincidencias exactas en clips de test de FLEURS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder FastConformer (48 capas, d=1280) + decoder GQA (8 capas, d=1024) |
| Parametros totales | 2.147.023.223 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit affine (group_size=64) en proyecciones lineales 2D; embeddings, convoluciones, normas y sesgos en FP16; BatchNorm1d plegada en FP32 dentro de depthwise_conv |
| Idiomas soportados | arabe, chino mandarin, neerlandes, ingles, frances, aleman, griego, italiano, japones, coreano, polaco, portugues, espanol, vietnamita (14 + deteccion automatica) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura encoder-decoder para ASR. El encoder es un FastConformer de 48 capas con dimension 1280, una variante de Conformer optimizada para eficiencia computacional en audio. El decoder es un transformer de 8 capas con atencion de grupos de consultas (GQA) y dimension 1024, lo que reduce el coste de memoria de la cache KV. Sobre esta base se anaden dos cabezas de alineamiento: una cabeza CTC para marcas de tiempo a nivel de palabra y una cabeza de fronteras de palabra con resolucion de 10 ms, acompanadas de un tokenizer de alineamiento (`alignment_tokenizer.json`).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada. La exportacion MLX cuantiza a 8 bits unicamente las proyecciones lineales 2D, manteniendo en FP16 los embeddings, convoluciones, normas y sesgos para preservar la precision, y pliega la BatchNorm1d en FP32 dentro de la convolucion depthwise. El autor verifica paridad con la implementacion Swift MLX frente al modelo original en BF16.

## Capacidades

- Transcripcion de audio a texto en 14 idiomas con deteccion automatica de idioma.
- Generacion de marcas de tiempo a nivel de palabra mediante cabeza CTC.
- Deteccion de fronteras de palabra con resolucion de 10 ms mediante cabeza dedicada.
- Soporte multilingue: arabe, chino mandarin, neerlandes, ingles, frances, aleman, griego, italiano, japones, coreano, polaco, portugues, espanol y vietnamita.
- Inferencia nativa en Apple Silicon a traves de MLX y la aplicacion Muesli.
- No se ha documentado soporte de tool calling, function calling, agentes, vision ni audio mas alla de la propia tarea ASR.

## Casos de uso

- Transcripcion de reuniones y entrevistas: el modelo genera texto con marcas de tiempo por palabra, lo que permite sincronizar la transcripcion con el audio y segmentar por hablante o por intervencion en aplicaciones de notas.
- Subtitulado automatico: las fronteras de palabra a 10 ms y las marcas CTC facilitan la generacion de subtitulos con tiempos ajustados para video, sin necesidad de un alineador externo.
- Aplicaciones de dictado en macOS: al ejecutarse de forma nativa en Apple Silicon con MLX, puede integrarse en herramientas de escritorio con latencia baja y sin conexion a la nube.
- Indexacion y busqueda de archivos de audio: la transcripcion multilingue con timestamps permite construir indices de texto buscable sobre archivos de audio y video en 14 idiomas.
- Analisis de contenido audiovisual multilingue: la deteccion automatica de idioma y el soporte de 14 lenguas permiten procesar lotes heterogeneos de audio sin configuracion manual por idioma.
- Accesibilidad: generacion de transcripciones en tiempo real o diferido para personas con discapacidad auditiva en entornos de habla no inglesa, aprovechando la cobertura de idiomas europeos y asiaticos.
- Investigacion en ASR: al ser Apache 2.0 y estar cuantizado, sirve como base para experimentos de ajuste fino o evaluacion en hardware de consumo Apple.

## Benchmarks y rendimiento

El autor reporta una comparacion de paridad entre la exportacion MLX 8-bit y el modelo original en BF16 sobre clips de test de FLEURS:

| Metrica | Resultado |
|---|---|
| CER frente a BF16 (14 idiomas) | 0,06 % |
| Coincidencia exacta en clips FLEURS | 25 de 28 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (WER en LibriSpeech, Common Voice, MMLU, etc.) para este modelo.

## Requisitos de hardware

- VRAM/unified memory estimada: el repo pesa aproximadamente 2,19 GB en safetensors, por lo que la inferencia requiere del orden de 2,5 a 3,5 GB de memoria unificada incluyendo overhead de runtime.
- Hardware objetivo: Apple Silicon (series M1, M2, M3, M4 y posteriores) con MLX. No esta pensado para GPU NVIDIA ni CUDA.
- Cabe en equipos de consumo Apple con 8 GB o mas de memoria unificada.
- Opciones de despliegue: framework MLX y la aplicacion Muesli (Swift). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que es un modelo ASR especifico y no un LLM de texto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Formato/hardware |
|---|---|---|---|---|
| Cohere Transcribe 2.0 MLX 8-bit (este) | 2,15 B | 14 + auto | Apache 2.0 | MLX, Apple Silicon |
| CohereLabs/cohere-transcribe-2.0 (original) | 2,15 B | 14 + auto | Apache 2.0 | BF16, generico (HF) |
| Whisper large-v3 | no disponible en la informacion | no disponible | no disponible | no disponible |
| Otros ASR comparables | no disponible | no disponible | no disponible | no disponible |

Solo se dispone de datos del modelo base original; no se han proporcionado cifras de benchmarks de alternativas en la informacion disponible.

## Limitaciones y advertencias

- Es un modelo especializado en ASR: no genera texto libre, no razona ni ejecuta codigo, por lo que no debe evaluarse como un LLM.
- La cuantizacion a 8 bits introduce una degradacion minima pero no nula (0,06 % CER reportado por el autor); en dominios acusticos dificiles la diferencia podria ser mayor.
- La cobertura linguistica se limita a 14 idiomas; lenguas no incluidas no estan soportadas.
- Riesgo de alucinacion en audio con ruido, silencios largos o habla solapada, comun en modelos encoder-decoder de ASR.
- Dependencia de hardware Apple Silicon y del framework MLX; no es portable a CUDA sin reconversion.
- Aunque la licencia es Apache 2.0 y permite uso comercial, conviene verificar las condiciones del modelo base original y de los datasets de entrenamiento no documentados.
- No se dispone de informacion sobre sesgos demograficos, acentos o variedades dialectales especificas.
- El repo tiene 0 descargas y 1 like en el momento de la consulta, lo que indica poca validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Muesli-HQ/cohere-transcribe-2.0-mlx-8bit
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Repositorio de la aplicacion Muesli: https://github.com/Muesli-HQ/muesli
