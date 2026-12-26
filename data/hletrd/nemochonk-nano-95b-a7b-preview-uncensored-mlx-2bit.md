# hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-2bit

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-2bit es una cuantización en 2 bits para MLX del modelo Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored, a su vez una variante "abliterated" (sin mecanismos de rechazo) de Mistral 5 Nano Preview, el modelo de mezcla de expertos (MoE) que Mistral AI desarrolló junto a NVIDIA dentro de la Nemotron Coalition. Cuenta con 95.200 millones de parámetros totales y 6.700 millones activos, y acepta texto e imagen como entrada para producir texto.

Esta versión concreta la publica el usuario hletrd y su objetivo es reducir el peso del modelo para que quepa en memoria unificada de Apple Silicon de 36 GB manteniendo los pesos de visión en BF16. El repositorio incluye safetensors estándar de MLX, el tokenizador tekken.json y un cargador Metal independiente, porque el soporte oficial de `mistral_large5` en `mlx-lm` todavía no está disponible.

La relevancia radica en que combina una ventana de contexto de 1 millón de tokens y capacidades multimodales con un despliegue local en 2 bits (2,59 bits por peso) sobre hardware de consumo Apple, algo poco habitual en un MoE de casi 100.000 millones de parámetros. El coste es una pérdida de calidad medible: divergencia KL media de 0,26538 y un 80,22 % de acuerdo top-1 frente a la referencia sin cuantizar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, base Mistral 5 Nano Preview (mistral_large5); cuantización MLX de 2 bits con grupos de 4/8 bits |
| Parámetros totales | 95,2 B (no verificado en esta variante por el autor del recuento) |
| Parámetros activos | 6,7 B |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantización | 2 bits con capas mixtas de 4 y 8 bits (2,59 bits por peso); pesos de visión en BF16 |
| Idiomas soportados | Alrededor de 50 idiomas según la documentación del modelo base; no disponible en detalle para esta variante |
| Licencia | Mistral 5 Ecosystem Open-Weight License (etiquetada como "other") |
| Formato de pesos | safetensors (formato MLX), tokenizador tekken.json |
| Pipeline | image-text-to-text |
| Tamaño del repositorio | 32,5 GB |
| Librería | mlx |
| Esfuerzo de razonamiento | Bajo / Alto / Máximo (por defecto: Alto) |
| Tokenizador | n4-v6, vocabulario de ~262 000 tokens |
| Modalidades | Entrada de texto e imagen, salida de texto |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos que activa 6,7 B de parámetros por token sobre un total de 95,2 B, lo que reduce el coste de inferencia respecto a un modelo denso equivalente. Es el primer modelo preentrenado conjuntamente por Mistral AI y NVIDIA a través de la Nemotron Coalition, entrenado en precisión MXFP4. La ventana de contexto alcanza 1 millón de tokens y el tokenizador n4-v6 cubre un vocabulario de unos 262 000 tokens. La documentación menciona un esfuerzo de razonamiento configurable (bajo, alto, máximo), lo que implica fases de entrenamiento con razonamiento extendido, aunque no se especifican los datos de entrenamiento, el número de tokens ni la composición del dataset.

Sobre el modelo base se aplicó un proceso de "abliteration" de rechazo en dos pasadas, que elimina los mecanismos que provocan negativas del modelo. Posteriormente se cuantizó a 2 bits para MLX con grupos de 4 y 8 bits, manteniendo los pesos de visión en BF16. Como `mlx-lm` aún no soporta la arquitectura `mistral_large5`, el repositorio incluye un cargador Metal independiente (`mlx_mistral_large5.py`) y soporte para el campo `reasoning_effort` en la API de chat de Mistral.

## Capacidades

- Generación de texto con razonamiento configurable en tres niveles (bajo, alto, máximo).
- Comprensión de imágenes y texto (image-text-to-text), con pesos de visión en BF16.
- Capacidades multilingües en torno a 50 idiomas.
- Ventana de contexto de 1 millón de tokens para documentos largos y sesiones agénticas extendidas.
- Razonamiento matemático y de código, respaldado por resultados de GSM8K y benchmarks de chat.
- Seguimiento de instrucciones evaluado con IFEval.
- Modo de razonamiento con etiquetas think que puede cerrarse explícitamente.
- Variante "uncensored/abliterated": reduce los rechazos, lo que amplía el rango de respuestas pero también el riesgo de contenido no filtrado.

## Casos de uso

- Atención al cliente automatizada: con 1 millón de tokens de contexto, el modelo puede mantener conversaciones multi-turno extensas con historial largo y documentos de soporte adjuntos sin truncar.
- Generación de código en producción: el MoE activa solo 6,7 B de parámetros, lo que permite servir código a alto volumen sobre una única GPU con coste de inferencia contenido.
- Análisis de documentos largos: informes, contratos o expedientes de cientos de miles de tokens caben en la ventana de contexto, y el esfuerzo de razonamiento "alto" o "máximo" mejora la precisión en tareas de extracción.
- Procesamiento multimodal: clasificación y descripción de imágenes, extracción de información de capturas o PDF renderizados, con entrada de texto e imagen y salida de texto.
- Despliegue local en Apple Silicon: la cuantización de 2 bits (32,48 GB) cabe en un Mac con 36 GB de memoria unificada, útil para prototipado y desarrollo sin GPU dedicada.
- Flujos agénticos de múltiples pasos: la ventana de 1M tokens y el razonamiento configurable permiten sesiones largas de agentes que acumulan observaciones y herramientas.
- Traducción y resumen multilingüe: cubre alrededor de 50 idiomas, adecuado para pipelines de traducción y resumen a escala.

## Benchmarks y rendimiento

Calidad de la cuantización MLX-2bit frente a la referencia nativa `mistralai/NemoChonk-Nano-95B-A7B-Preview` (160×512 tokens, incluye el desplazamiento por abliteration):

| Variante | Tamaño | bpw | Mean KL | Wiki KL | Chat KL | Held KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX-2bit (2-bit + 4/8-bit) | 32,48 GB | 2,59 | 0,26538 | 0,26702 | 0,21294 | 0,31618 | 80,22 % | 7/7 |

Capacidad frente al modelo base, evaluado en GGUF `MXFP4_MOE` con `llama.cpp`, decodificación greedy (`temperature=0`), `reasoning_effort="low"`, etiquetas think cerradas y `max_length=8192`:

| Tarea | Métrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 83,43 % | 81,61 % | -1,82 pp |
| GSM8K (5-shot) | Strict / Flex | 93,86 % / 91,51 % | 92,65 % / 81,73 % | -1,21 / -9,78 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 72,78 % | 72,10 % | -0,68 pp |
| HellaSwag (10-shot) | Acc (norm) | 83,92 % | 83,78 % | -0,14 pp |
| IFEval (0-shot) | Prompt / Inst strict | 72,64 % / 79,26 % | 71,72 % / 79,38 % | -0,92 / +0,12 pp |

## Requisitos de hardware

- VRAM/memoria estimada: 32,5 GB de pesos (32,48 GB según la tabla de la variante) para la cuantización MLX-2bit; requiere al menos 36 GB de memoria unificada en Apple Silicon para incluir el overhead de inferencia.
- GPU recomendadas para el modelo base sin cuantizar: 1× H100 o 1× H200 en FP8.
- Consumer GPU: la versión MLX-2bit está pensada para Apple Silicon con 36 GB de memoria unificada; no se indica compatibilidad con GPU consumer NVIDIA, ya que el formato es MLX.
- Opciones de despliegue: MLX en macOS con el cargador independiente `mlx_mistral_large5.py` incluido en el repositorio; para el modelo base se menciona GGUF con `llama.cpp` en evaluaciones. No se indica soporte de vLLM, TGI u Ollama para esta variante.
- Latencia y throughput: no disponibles.

Instrucciones de inicio rápido del repositorio:

```bash
pip install mlx mistral-common huggingface-hub
python3 -c '
import mlx.core as mx
from huggingface_hub import snapshot_download
from mistral_common.tokens.tokenizers.mistral import MistralTokenizer
from mistral_common.protocol.instruct.request import ChatCompletionRequest
from mistral_common.protocol.instruct.messages import UserMessage
import sys
local = snapshot_download("Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-2bit")
sys.path.insert(0, local)
import mlx_mistral_large5 as m5
model = m5.load_mlx_model(local)
tok = MistralTokenizer.from_file(f"{local}/tekken.json")
ids = tok.encode_chat_completion(
    ChatCompletionRequest(messages=[UserMessage(content="What is the capital of Australia?")], reasoning_effort="low")
).tokens
logits, _ = model(mx.array([ids], dtype=mx.int32))
print("next token:", int(mx.argmax(logits[0, -1])))
'
```

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notable |
|---|---:|---:|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-2bit (este) | 95,2 B totales / 6,7 B activos | 1 M | Mistral 5 Ecosystem Open-Weight | Apple Silicon, 32,5 GB | Cuantización 2-bit MLX, multimodal, abliterated |
| Mistral 5 Nano Preview (base) | 95,2 B / 6,7 B activos | 1 M | Mistral 5 Ecosystem Open-Weight | 1× H100/H200 FP8 | Referencia oficial sin abliteration |
| NemoChonk-Nano-95B-A7B-Preview-Uncensored (bf16) | 95,2 B / 6,7 B activos | 1 M | Mistral 5 Ecosystem Open-Weight | No disponible | Variante sin cuantizar, mayor precisión |

No se dispone de datos de otros modelos comparables de misma arquitectura y tamaño en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 2 bits introduce pérdida de calidad medible: divergencia KL media de 0,26538 y un 80,22 % de acuerdo top-1 frente a la referencia sin cuantizar.
- La variante "uncensored/abliterated" elimina mecanismos de rechazo, por lo que puede generar contenido que el modelo base rechazaría; requiere filtros adicionales antes de exponerla a usuarios finales.
- La abliteration empeora el rendimiento en algunas tareas: -1,82 pp en MMLU, -1,21 pp en GSM8K strict y -9,78 pp en GSM8K flex.
- El soporte oficial de `mistral_large5` en `mlx-lm` aún no está disponible; el repositorio depende de un cargador Metal independiente no oficial (`mlx_mistral_large5.py`), lo que introduce una dependencia de mantenimiento.
- Licencia "Mistral 5 Ecosystem Open-Weight License": es necesario revisar las condiciones de uso comercial y de redistribución en el archivo `LICENSE.md` antes de producción.
- Alto riesgo de alucinación inherente a modelos de lenguaje de gran escala; no se documentan medidas específicas de mitigación en esta variante.
- No se detallan los datos de entrenamiento ni las evaluaciones de sesgos, por lo que no se pueden cuantificar sesgos conocidos.
- El contexto de 1 millón de tokens no está verificado en esta cuantización de 2 bits sobre hardware concreto.
- El repositorio pesa 32,5 GB, lo que implica un coste de descarga y almacenamiento considerable.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-2bit
- Modelo base: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored
- Modelo base sin cuantizar (referencia): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio de cuantización comunitaria: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq
- Perfil de Mistral en Hugging Face: https://huggingface.co/mistralai
- Benchmark completo de la variante (referenciado en la model card): BENCHMARKS.md dentro del repositorio
