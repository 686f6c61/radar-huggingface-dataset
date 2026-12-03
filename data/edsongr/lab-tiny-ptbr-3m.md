# edsongr/lab-tiny-ptbr-3M

## Resumen

lab-tiny-ptbr-3M es un modelo de lenguaje minúsculo de 2.623.616 parámetros entrenado desde cero en portugués de Brasil por el autor independiente edsongr. Forma parte de un estudio de replicación del trabajo TinyStories (Eldan y Li, 2023) que abarca siete tamanos (1M, 3M, 7M, 9M, 13M, 22M y 33M), todos entrenados sobre los mismos datos y en el mismo orden para permitir comparaciones controladas entre escalas.

El modelo resuelve un problema acotado: generar historias infantiles cortas y textos divulgativos sobre historia a partir de peticiones estructuradas, dentro de un dominio muy restringido. No es un modelo de propósito general ni está pensado para producción; su valor es experimental, como punto de medida del umbral mínimo de parámetros necesario para que emerja gramática coherente en portugués.

La arquitectura es un transformer decoder-only con RoPE, RMSNorm, MLP GELU de factor 4x y embeddings de entrada y salida compartidos, con 128 dimensiones, 8 capas, 4 cabezas de atención, contexto de 1024 tokens y vocabulario BPE propio de 8192 tokens. Se distribuye en dos variantes: `base/` (preentrenamiento, continuación de texto) y `sft/` (ajuste fino supervisado sobre peticiones estructuradas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con RoPE, RMSNorm, MLP GELU 4x y embeddings de entrada/salida compartidos |
| Parametros totales | 2.623.616 (1.575.040 sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | Portugues de Brasil (pt-BR) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria PyTorch; no usa `transformers`) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 8 capas con dimension 128 y 4 cabezas de atencion, que emplea rotary position embeddings (RoPE), normalizacion RMSNorm, una MLP con activacion GELU de expansion 4x y pesos de embedding compartidos entre entrada y salida. El vocabulario es un BPE propio de 8192 tokens entrenado para el estudio. La implementacion vive en `model.py` y no depende de la libreria `transformers`, solo de `torch`, `tokenizers` y `safetensors`.

El preentrenamiento cubre 3 epocas sobre aproximadamente 3 GB de texto (676 millones de tokens), lo que equivale a 2,03 mil millones de tokens procesados. Los datos se reparten a partes iguales entre tres fuentes: historias y textos sobre historia generados en el propio estudio con Gemma 3, el dataset Boakpe/historinhas y el dataset DominuZ/TinyStories-pt-BR. Los siete tamanos del estudio ven exactamente los mismos datos en el mismo orden. El ajuste fino (SFT) usa 30.000 pares peticion-respuesta extraidos de los datos generados y excluidos del preentrenamiento, durante 3 epocas y con la perdida calculada solo sobre la respuesta. Una fraccion pequena de los datos generados (aproximadamente el 1,5% del preentrenamiento y el 1,4% del SFT) proviene de Gemini Flash-Lite y no se redistribuye.

## Capacidades

- Generacion de texto en portugues de Brasil dentro del dominio de historias infantiles cortas.
- Continuacion de texto en la variante `base/` a partir de un prefijo como "Era uma vez".
- Generacion condicionada por peticion estructurada en la variante `sft/`, con campos opcionales como `Tipo`, `Publico`, `Palavras`, `Personagens`, `Cenario`, `Tom`, `Estilo`, `Problema`, `Caracteristicas`, `Final` y `Tamanho`.
- Generacion de textos divulgativos sobre historia mediante el tipo `texto sobre historia`, con campos `Tema`, `Foco`, `Publico`, `Formato`, `Analogia`, `Palavra`, `Tom` y `Tamanho`.
- Adaptacion a franjas de publico predefinidas: 3 a 5, 6 a 8 y 9 a 11 anos, y adolescentes de 12 a 14 anos.
- No soporta tool calling, function calling, razonamiento multi-paso, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion sobre leyes de escala en modelos de lenguaje: el modelo sirve como punto de 3M parametros dentro de una serie controlada de siete tamanos entrenados con los mismos datos, lo que permite medir la emergencia de gramatica y coherencia en funcion del numero de parametros.
- Generacion de cuentos infantiles de relleno para pruebas: util para poblar pipelines de demostracion o tests de integracion que necesiten texto en portugues con estructura narrativa, sin coste de inferencia apreciable.
- Docencia y divulgacion: ejemplo minimo y ejecutable en CPU de como se entrena un modelo de lenguaje desde cero, con codigo propio y sin dependencia de `transformers`.
- Experimentos de destilacion o inicializacion: su tamano reducido permite usarlo como modelo alumno o como inicializacion en estudios de transferencia dentro del dominio de historias cortas.
- Evaluacion de metodologias de evaluacion automatica: el estudio compara notas de un evaluador LLM (DeepSeek V4 Pro) sobre 210 textos generados a partir de 70 peticiones, lo que lo convierte en un banco de pruebas para metricas de calidad textual.
- Generacion condicionada por restricciones lexicas: la variante `sft/` acepta listas de palabras obligatorias (`Palavras`) y personajes (`Personagens`), util para experimentos sobre controlabilidad en modelos pequenos.
- Prototipado de interfaces de prompt estructurado: el esquema de campos clave-valor sirve para validar disenos de API de generacion antes de migrar a modelos mayores.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perdida de validacion (preentrenamiento) | 2,407 |
| Perdida (SFT) | 2,251 |
| Nota media (1-5, evaluador LLM) | 2,25 |
| Coherencia (1-5) | 1,82 |
| Adecuacion al publico (1-5) | 2,49 |
| Nota media de los textos de referencia | 4,51 |

Las notas provienen de un evaluador LLM (DeepSeek V4 Pro) sobre 210 textos generados por la variante SFT a partir de una bateria de 70 peticiones. El autor indica que ninguno de los modelos del estudio produce textos coherentes de forma consistente: la gramatica emerge antes que la coherencia, patron observado tambien en TinyStories, pero con coherencia muy inferior a la del estudio original. No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 50 MB en fp32 para los pesos (2,6M parametros), y el modelo completo con tokenizador cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; funciona en CPU sin problemas. Cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) es sobradamente suficiente.
- Cabe en GPU consumer: si, en todas, incluidos iGPU y dispositivos de bajos recursos.
- Opciones de despliegue: inferencia directa con PyTorch mediante el script `gerar.py` del repositorio; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al no usar `transformers` no es compatible sin adaptacion con esos servidores.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano, la generacion de 1024 tokens en CPU deberia completarse en el orden de segundos, pero no se aportan medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| lab-tiny-ptbr-3M | 2,62M | 1024 | pt-BR | Apache-2.0 | Estudio TinyStories, sin `transformers` |
| Otros tamanos del mismo estudio (1M, 7M, 9M, 13M, 22M, 33M) | 1M-33M | 1024 | pt-BR | Apache-2.0 | Mismos datos y orden; comparacion directa de escala |
| TinyStories original (Eldan y Li, 2023) | 1M-33M aprox. | no disponible | en | no disponible | Referencia metodologica en ingles |
| DominuZ/TinyStories-pt-BR | no disponible | no disponible | pt-BR | CDLA-Sharing-1.0 | Fuente de datos del preentrenamiento, no modelo comparable directo |

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion: el autor declara explicitamente que no sirve para uso en produccion.
- Coherencia baja: los textos presentan contradicciones frecuentes y hechos historicos erroneos; la nota media de coherencia es 1,82 sobre 5.
- Dominio muy restringido: entrenado solo con textos infantiles cortos; fuera de ese dominio la salida carece de sentido.
- Contexto limitado a 1024 tokens, insuficiente para conversaciones multi-turno o documentos largos.
- Un solo idioma: portugues de Brasil; no hay soporte multilingue.
- Sesgos heredados de los generadores de datos (Gemma 3, GPT-3.5/4 a traves de TinyStories y el generador de Historinhas), incluyendo posibles sesgos de representacion en personajes y roles.
- Riesgo alto de alucinacion factual, especialmente en los textos sobre historia.
- Restricciones de licencia: el codigo y los pesos son Apache-2.0, pero parte de los datos de entrenamiento (Gemini Flash-Lite, aproximadamente 1,5% del preentrenamiento y 1,4% del SFT) no se redistribuye; el resto de fuentes son CDLA-Sharing-1.0 y Apache-2.0.
- No es compatible de forma nativa con `transformers`, vLLM, llama.cpp, Ollama ni TGI; requiere el codigo propio del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/edsongr/lab-tiny-ptbr-3M
- Repositorio del estudio (codigo, analisis y memoria): https://github.com/Edsongr/Laboratorio-TinyStories-PT-BR
- Paper original TinyStories: https://arxiv.org/abs/2305.07759
- Dataset Boakpe/historinhas: https://huggingface.co/datasets/Boakpe/historinhas
- Dataset DominuZ/TinyStories-pt-BR: https://huggingface.co/datasets/DominuZ/TinyStories-pt-BR
