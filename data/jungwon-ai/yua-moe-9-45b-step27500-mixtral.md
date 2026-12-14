# jungwon-ai/YUA-MoE-9.45B-step27500-mixtral

## Resumen

YUA MoE 9.45B (step 27.500) es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por jungwon-ai. Se trata de un modelo base, es decir, con el preentrenamiento detenido en el paso 27.500 del bloque MoE tras consumir aproximadamente 7B de tokens en la parte MoE y 42B en la parte densa, y que todavía no ha pasado por un ajuste fino conversacional. La versión que nos ocupa, con el sufijo `-mixtral`, contiene exactamente los mismos pesos que el checkpoint original pero reempaquetados en el formato estándar de Mixtral, lo que permite cargarlo con `transformers`, vLLM y llama.cpp sin necesidad de `trust_remote_code`.

La arquitectura sigue el bloque decodificador `mixtral` de MaxText: RMSNorm, atención con GQA de 32 cabezas de consulta frente a 8 de clave/valor, RoPE con theta de 500.000, 8 expertos con top-2 y activación SwiGLU. El modelo está orientado a generación de texto multilingüe en coreano, inglés, japonés y chino, y se distribuye bajo licencia Apache 2.0.

Su relevancia radica en dos factores: por un lado, la conversión verificada al formato Mixtral (diferencia máxima de logits de 1,7e-6 y coincidencia top-1 del 100 % frente al código original) elimina la fricción de integración; por otro, su naturaleza de modelo base lo convierte en un punto de partida para ajustes finos posteriores, no en un asistente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder MoE (bloque `mixtral` de MaxText): RMSNorm, GQA 32/8, RoPE theta=500k, SwiGLU, 8 expertos top-2 |
| Parametros totales | 9,45B (según el nombre del modelo; recuento sin verificar) |
| Parametros activos | top-2 de 8 expertos (proporción exacta no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; existe repo GGUF para llama.cpp/Ollama |
| Idiomas soportados | coreano (ko), inglés (en), japonés (ja), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Mixtral estándar); GGUF disponible en repo aparte |

## Arquitectura y entrenamiento

El modelo emplea un decodificador transformer con capas de mezcla de expertos: cada bloque contiene 8 expertos y enruta cada token a los 2 con mayor puntuación (top-2), lo que reduce el coste de cómputo por token frente a un modelo denso del mismo tamaño total. La atención usa GQA con 32 cabezas de consulta y 8 de clave/valor, RoPE con theta de 500.000 para favorecer la extrapolación de contexto, RMSNorm y activación SwiGLU. El tokenizador es SentencePiece con normalización `nmt_nfkc`, que aplica NFKC y convierte saltos de línea y tabuladores en espacios; como consecuencia, el modelo nunca ha visto un token de salto de línea y genera código en una sola línea. No se entrena con token BOS.

El entrenamiento se realizó con el bloque `mixtral` de MaxText y se detuvo en el paso 27.500 del MoE, tras aproximadamente 7B de tokens en la fase MoE y 42B en la fase densa. No se menciona en la información disponible el uso de RLHF, DPO ni ninguna otra fase de alineación; se trata, por tanto, de un checkpoint puramente de preentrenamiento. La conversión al formato Mixtral solo renombra tensores y fue validada con el script `tools/test_mixtral_parity.py`, que reporta una diferencia máxima de logits de 1,7e-6 y un 100 % de coincidencia top-1 sobre los pesos reales.

## Capacidades

- Generación de texto autoregresiva en coreano, inglés, japonés y chino.
- Continuación de texto y completado de frases; el ejemplo de la model card muestra respuestas factuales simples ("The capital of France is Paris...").
- Generación de código, aunque limitada a una sola línea por la normalización del tokenizador que elimina saltos de línea.
- Capacidad multilingüe limitada a los cuatro idiomas del corpus de entrenamiento.
- No dispone de ajuste conversacional: la plantilla ChatML incluida (`<|im_start|>`/`<|im_end|>`, ids 4/5) está pensada para futuros ajustes finos, pero el modelo base no la ha aprendido.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Punto de partida para ajuste fino supervisado (SFT): al ser un modelo base multilingüe con licencia Apache 2.0, es adecuado para entrenar asistentes conversacionales específicos de dominio en coreano, japonés, chino o inglés, aprovechando la plantilla ChatML ya incluida.
- Investigación en enrutamiento MoE: la arquitectura de 8 expertos top-2 permite estudiar el comportamiento de los expertos, el balanceo de carga y la especialización por idioma o dominio sin partir de cero.
- Generación de texto multilingüe por lotes: útil para tareas de completado, paráfrasis o expansión de textos en los cuatro idiomas soportados mediante inferencia con vLLM.
- Evaluación comparativa de formatos: al estar disponible tanto en safetensors (formato Mixtral) como en GGUF, sirve para comparar latencia y calidad entre `transformers`, vLLM y llama.cpp sobre los mismos pesos.
- Experimentos de destilación o poda: el tamaño de 9,45B totales con activación parcial lo hace manejable como modelo profesor o alumno en pipelines de compresión.
- Docencia y reproducción de entrenamientos con MaxText: el repositorio de GitHub incluye herramientas de conversión y entrenamiento que permiten reproducir el pipeline completo.
- Base para investigación en tokenización: la normalización `nmt_nfkc` y la ausencia de BOS son un caso de estudio útil sobre cómo afecta el tokenizador a la generación de código y a la estructura de documentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo de 9,45B parámetros totales en safetensors ocupa en torno a 18,9 GB en precisión de 16 bits (tamaño del repo), por lo que requiere al menos 20-24 GB de VRAM para cargarse sin cuantizar; el dato exacto de pesos no está verificado.
- GPU recomendadas: para precisión completa, A100 40 GB, H100 o L40S; para cuantización en 4 bits, tarjetas de 12-16 GB como RTX 4070 Ti, RTX 4080 o RTX 4090 podrían ser suficientes, aunque no se documenta soporte oficial de cuantización en la model card.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) con cuantización o incluso en 16 bits ajustando el reparto; no confirmado por el autor.
- Opciones de despliegue: `transformers` (con `use_fast=False` en el tokenizador), vLLM, llama.cpp y Ollama mediante el repo GGUF `jungwon-ai/YUA-MoE-9.45B-step27500-GGUF`, y text-generation-inference (tag `text-generation-inference`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| YUA MoE 9.45B step 27500 (mixtral) | 9,45B totales, MoE top-2 de 8 | no disponible | Apache 2.0 | safetensors, GGUF | Modelo base, sin ajuste conversacional; multilingüe ko/en/ja/zh |
| Mixtral 8x7B (Mistral AI) | 46,7B totales, 12,9B activos | 32k | Apache 2.0 | safetensors, GGUF | Referencia de arquitectura; mucho mayor y con benchmarks publicados |
| Qwen2.5-7B | 7,6B densos | 128k | Apache 2.0 (mayoría de variantes) | safetensors, GGUF | Alternativa densa con contexto largo y benchmarks públicos |
| no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de comparativas directas publicadas para este checkpoint |

## Limitaciones y advertencias

- Es un modelo base sin ajuste conversacional: no responde de forma fiable a instrucciones ni mantiene diálogos multi-turno; la plantilla ChatML incluida no ha sido aprendida.
- El tokenizador convierte saltos de línea y tabuladores en espacios, por lo que la generación de código estructurado o de documentos con formato es inviable sin postprocesado.
- No se debe usar el tokenizador rápido (`use_fast=True`): no reproduce la normalización `nmt_nfkc` y produce resultados distintos.
- No se entrena con token BOS; añadirlo puede degradar la calidad de las generaciones.
- Riesgo de alucinación inherente a un modelo de preentrenamiento sin alineación; no se documentan evaluaciones de sesgo ni de seguridad.
- Cobertura lingüística limitada a coreano, inglés, japonés y chino; el rendimiento en castellano no está garantizado.
- La longitud de contexto no está documentada, lo que impide planificar despliegues con ventanas largas.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo base sin ajuste fino requerirá evaluación previa de calidad y seguridad por parte del integrador.
- El recuento de parámetros (9,45B) no está verificado y no debe usarse para inferir el tamaño exacto de los pesos ni la VRAM necesaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jungwon-ai/YUA-MoE-9.45B-step27500-mixtral
- Modelo base original: https://huggingface.co/jungwon-ai/YUA-MoE-9.45B-step27500
- Versión GGUF: https://huggingface.co/jungwon-ai/YUA-MoE-9.45B-step27500-GGUF
- Repositorio de código y herramientas: https://github.com/yuaone/yua
- Script de verificación de paridad: https://github.com/yuaone/yua/blob/main/tools/test_mixtral_parity.py
