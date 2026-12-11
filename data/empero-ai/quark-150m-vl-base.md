# empero-ai/Quark-150M-VL-Base

## Resumen

Quark-150M-VL-Base es un checkpoint experimental de tipo vision-lenguaje (VLM) de la familia Quark-150M-VL, desarrollado por empero-ai. Se construye injertando una torre visual SigLIP2-Base-384 (Apache 2.0, de Google) sobre el modelo de lenguaje Quark-150M-1M-RL mediante un proyector MLP con pixel-shuffle espacial 2×2. El resultado es un modelo de aproximadamente 261,4 millones de parametros totales que combina un backbone de lenguaje de 165,3M con una ViT de 93,2M y un proyector de 2,95M.

La relevancia de este checkpoint radica en su capacidad de generalizacion de longitud en contexto multi-imagen: aunque solo se entreno con hasta 16 imagenes por prompt (2.304 tokens visuales), es capaz de realizar recuperacion zero-shot con hasta 256 imagenes en un unico prompt (36.864 tokens visuales) gracias al backbone de 1M de contexto de Quark, que combina atencion local SWA-256 con atencion global GQA y extension YaRN. Esto se consigue con RoPE 1D plano, sin M-RoPE.

Se trata de un artefacto de investigacion experimental, no evaluado para seguridad ni para uso en produccion. Su interes es demostrar que un modelo de lenguaje pequeno con un diseno de atencion hibrida local/global puede soportar recuperacion multi-imagen a longitudes muy superiores a las vistas en entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM hibrido: LLM Quark (transformer con atencion local SWA-256 + conv-4 y atencion global GQA) + ViT SigLIP2-Base-384 + proyector MLP pixel-shuffle 2×2 |
| Parametros totales | 261.384.320 (165,3M LLM + 93,2M ViT + 2,95M proyector) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.048.576 tokens (evaluado hasta 256 imagenes / 36.864 tokens visuales zero-shot) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El backbone de lenguaje es Quark-150M-1M-RL, un transformer de 16 capas que alterna 12 capas de atencion local con ventana deslizante de 256 tokens mas convolucion de 4, y 4 capas de atencion global con GQA. Incorpora DSRes (DeepSeek residual) y SandwichNorm, ademas de MGVR, y utiliza RoPE 1D plano con extension YaRN hasta 1M de tokens. La torre visual es SigLIP2-Base-384 de Google, con parches de 16×16 sobre entradas de 384×384. El proyector aplica un pixel-shuffle espacial 2×2 que reduce la secuencia visual a 144 tokens por imagen, mediante RMSNorm(3072) → Linear → GELU → Linear.

El entrenamiento de esta etapa (Stage-3) se centra en multi-imagen y contexto largo, partiendo de Quark-150M-VL-Raw (Stage-2, SFT multimodal de imagen unica). El modelo solo se entreno con hasta 16 imagenes por prompt (2.304 tokens visuales); las capacidades con 32–256 imagenes son generalizacion de longitud zero-shot. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset, ni si se uso RLHF o DPO en esta etapa. Los tokens visuales especiales son `[IMAGE]` (32772), `[/IMAGE]` (32773) y `<|image_pad|>` (32774), dentro del vocab_size de 32.896.

## Capacidades

- Generacion de texto e image-text-to-text conversacional.
- Razonamiento visual basico: color, forma, conteo y relaciones espaciales (100% en pruebas sinteticas).
- OCR en imagen unica (92% en OCR sintetico de 4–6 caracteres; 12,5% en TextVQA).
- Respuesta a preguntas sobre imagenes (VQAv2 50%) y graficos (ChartQA 25%).
- Recuperacion multi-imagen tipo needle-in-a-haystack zero-shot hasta 256 imagenes.
- Soporte de multiples imagenes por prompt con tokens especiales de delimitacion.
- Capacidades de texto intactas tras el injerto multimodal (aritmetica, trivia, Python).
- Capacidad multilingue: solo ingles.
- No se menciona soporte de tool calling, function calling ni modo thinking en la informacion disponible.

## Casos de uso

- Recuperacion visual multi-imagen: dado un prompt con decenas o cientos de imagenes, localizar una forma u objeto concreto (Shape-NIAH) o un texto concreto (OCR-NIAH). Adecuado por su generalizacion de longitud zero-shot hasta 256 imagenes.
- Investigacion sobre extrapolacion de contexto: banco de pruebas para estudiar como un LLM pequeno con atencion hibrida local/global generaliza a longitudes no vistas en entrenamiento.
- Prototipado de pipelines VLM de bajo coste: con 261M de parametros, sirve para validar arquitecturas de proyector y fusion vision-lenguaje antes de escalar.
- Analisis de documentos multi-pagina en fase de prueba: comparar o resumir varias imagenes en un mismo prompt (con las limitaciones de OCR observadas).
- Preguntas sobre graficos y tablas simples: ChartQA al 25% permite experimentacion basica en extraccion de tendencias de figuras.
- Educacion e investigacion academica: al ser Apache 2.0 y de tamano reducido, es util para demos y experimentos reproducibles en entornos con GPU consumer.
- Verificacion de comprension espacial: tareas sinteticas de conteo y posicion relativa con fiabilidad alta (100% en pruebas del autor).

## Benchmarks y rendimiento

Multi-image visual needle-in-a-haystack (zero-shot):

| Imagenes / prompt | Tokens visuales | vs. max. entrenamiento | Shape-NIAH | OCR-NIAH |
|:---:|:---:|:---:|:---:|:---:|
| 4 | 576 | in-dist | 100,0% (15/15) | 100,0% (15/15) |
| 8 | 1.152 | in-dist | 100,0% (15/15) | 100,0% (15/15) |
| 16 | 2.304 | 1× | 100,0% (15/15) | 100,0% (15/15) |
| 32 | 4.608 | 2× zero-shot | 100,0% (15/15) | 86,7% (13/15) |
| 64 | 9.216 | 4× zero-shot | 93,3% (14/15) | 66,7% (10/15) |
| 128 | 18.432 | 8× zero-shot | 100,0% (10/10) | 60,0% (6/10) |
| 256 | 36.864 | 16× zero-shot | 40,0% (2/5) | 60,0% (3/5) |

Benchmarks de imagen unica:

| Benchmark | Ablacion 224px (49 tok/img) | Quark-150M-VL-Raw (Stage 2) | Quark-150M-VL-Base (este repo) |
|:---|:---:|:---:|:---:|
| Sintetico: color + forma / conteo / espacial | 100% / 92% / 80% | 100% / 100% / 100% | 100% / 100% / 100% |
| Sintetico: OCR 4–6 caracteres (25) | 0,0% | 100,0% | 92,0% |
| VQAv2 held-out (40) | 22,5% | 47,5% | 50,0% |
| TextVQA held-out (40) | 7,5% | 25,0% | 12,5% |
| ChartQA held-out (40) | 7,5% | 10,0% | 25,0% |
| Sanidad solo texto (`17 * 23`, trivia, Python) | intacto | intacto | intacto (`391`) |

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, el modelo ocupa aproximadamente 0,5 GB de pesos (261M parametros); con overhead de activaciones y KV cache para contexto largo, se recomienda al menos 4–8 GB de VRAM.
- GPU recomendadas: cualquier GPU con soporte bfloat16; una RTX 4090 o A100/H100 sobran para el modelo, pero facilitan el manejo de contextos de 36K+ tokens visuales.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 8 GB o mas (RTX 3060, RTX 4060, etc.).
- Opciones de despliegue: transformers con `trust_remote_code=True` (unica via documentada); no se menciona soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Quark-150M-VL-Base | 261,4M | 1.048.576 tokens | Apache 2.0 | Multi-imagen zero-shot hasta 256 imagenes; solo ingles; experimental |
| Quark-150M-VL-Raw | no disponible | no disponible | Apache 2.0 | Etapa previa (Stage-2), imagen unica; mejor TextVQA (25%) |
| Quark-150M-OCR-SFT | no disponible | no disponible | Apache 2.0 | AnyRes 5 tiles, OCRBench 147/1000 |
| SigLIP2-Base-384 | no disponible | no disponible | Apache 2.0 | Solo vision, no generativo |

No se dispone de datos de otros VLM de tamano comparable en la informacion proporcionada para una comparativa mas amplia.

## Limitaciones y advertencias

- Artefacto de investigacion experimental: el autor indica explicitamente que no ha sido evaluado para seguridad ni para uso en produccion.
- Solo soporta ingles; no hay capacidades multilingues.
- Riesgo de alucinacion no cuantificado; los benchmarks son de conjuntos muy reducidos (15, 40 o 25 ejemplos), por lo que la fiabilidad estadistica es baja.
- Degradacion notable en OCR-NIAH a partir de 64 imagenes (66,7%) y caida fuerte en Shape-NIAH a 256 imagenes (40%).
- El OCR en imagen unica empeora respecto a la etapa anterior (TextVQA 12,5% frente a 25% en VL-Raw).
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del repositorio.
- No se documentan sesgos conocidos ni evaluaciones de robustez.
- Licencia Apache 2.0 permite uso comercial, pero al ser un modelo experimental sin evaluacion de seguridad, su uso en produccion conlleva riesgos no mitigados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/empero-ai/Quark-150M-VL-Base
- Modelo base de lenguaje: https://huggingface.co/empero-ai/Quark-150M-1M-RL
- Etapa previa (Stage-2): https://huggingface.co/empero-ai/Quark-150M-VL-Raw
- Variante OCR-SFT: https://huggingface.co/empero-ai/Quark-150M-OCR-SFT
- Variante OCR-RL: https://huggingface.co/empero-ai/Quark-150M-OCR-RL
- Torre visual: https://huggingface.co/google/siglip2-base-patch16-384
