# ElvanoSaputra12/PIHC_1M_v1.0

## Resumen

PIHC 1M v1.0 es un modelo de lenguaje de nivel de caracter (character-level), de tipo decoder-only Transformer causal, desarrollado desde cero en PyTorch por el autor independiente ElvanoSaputra12. Con 1.843.692 parámetros (~1,84 M), 4 bloques Transformer, 6 cabezas de atención y una dimensión de embedding de 192, está pensado como un proyecto ligero de experimentación más que como un modelo de propósito general.

El modelo es bilingüe (inglés e indonesio) y se entrenó sobre un dataset propio (`ElvanoSaputra12/pihc-custom-dataset`) con un formato de prompt concreto: instrucción precedida de "User:" y respuesta precedida de "PIHC:", terminada con el token de fin de texto. Su ventana de contexto es de únicamente 128 caracteres.

Su relevancia es limitada pero clara: sirve como ejemplo didáctico de entrenamiento de un Transformer character-level completo (vocabulario de caracteres, tokenizador propio con `stoi`/`itos`, checkpoint en `.pth`) y como base para experimentos de generación muy corta con saludos, respuestas de identidad y prompts bilingües breves. No está orientado a razonamiento, conocimiento factual extenso ni producción real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal, character-level |
| Parámetros totales | 1.843.692 (~1,84 M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 caracteres (`block_size`) |
| Tipos de cuantización | no disponible (solo pesos PyTorch `.pth` sin cuantizar) |
| Idiomas soportados | inglés (`en`) e indonesio (`id`) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pth` (checkpoint con `config`, `stoi`, `itos`) |

Detalles adicionales de arquitectura: 4 capas (`n_layer`), 6 cabezas de atención (`n_head`), `n_embd` = 192, activación GELU y normalización Pre-LayerNorm.

## Arquitectura y entrenamiento

Arquitectura Transformer convencional decoder-only con atención causal, sin mecanismos de eficiencia como atención lineal, decodificación especulativa ni capas SSM. El tokenizador es de nivel de carácter: el checkpoint incluye los diccionarios `stoi` (carácter a índice) e `itos` (índice a carácter), lo que implica un vocabulario muy reducido y dependiente del conjunto de entrenamiento.

El entrenamiento se realizó en CUDA con optimizador AdamW, tasa de aprendizaje 5e-4, tamaño de batch 32 y 8.000 iteraciones. El número total de tokens de entrenamiento, la composición exacta del dataset y si se aplicaron técnicas de alineación (RLHF, DPO, SFT) no están disponibles en la información proporcionada. El formato de prompt esperado es:

```
User: <instruction>
PIHC: <output>
<|endoftext|>
```

No se documentan innovaciones técnicas destacables ni datos adicionales de preentrenamiento.

## Capacidades

- Generación de texto a nivel de carácter en inglés e indonesio, limitada a secuencias de como máximo 128 caracteres.
- Respuesta a prompts cortos con el formato `User:` / `PIHC:`.
- Saludos, respuestas de identidad y continuaciones muy breves (según la propia model card).
- Capacidad bilingüe básica (inglés e indonesio) con vocabulario de caracteres.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento (etiquetas think), visión, audio ni otras capacidades especiales.

## Casos de uso

- Experimentación didáctica con modelos character-level: cargar el checkpoint `.pth`, inspeccionar `config`, `stoi` e `itos` y reproducir el pipeline de entrenamiento en PyTorch para estudiar cómo funciona un Transformer causal desde cero.
- Pruebas de prompts de saludo e identidad: el modelo está entrenado con el formato `User:` / `PIHC:` y puede generar respuestas muy cortas del tipo "hola, soy PIHC" o equivalentes, útil como demo mínima.
- Prototipos de generación de texto en indonesio e inglés a nivel de carácter: permite validar pipelines de generación (temperatura, top-k, muestreo) en un modelo de 1,84 M de parámetros que cabe en CPU.
- Investigación sobre tokenización a nivel de carácter: comparar vocabulario de caracteres frente a BPE/subword en tareas de generación corta y analizar el impacto en la longitud de contexto efectiva (128 caracteres).
- Base para fine-tuning experimental: al ser un checkpoint PyTorch con licencia MIT, se puede adaptar a vocabularios o dominios muy específicos (por ejemplo, cadenas de texto de formato fijo) aunque el alcance será limitado.
- Demostraciones educativas de despliegue: cargar el modelo con `huggingface_hub` y ejecutar inferencia en CPU para ilustrar el flujo completo de publicación de un modelo en Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB. Con 1,84 M de parámetros en FP32, el peso ronda los 7,4 MB; el consumo real lo domina el contexto (128 caracteres) y el overhead de PyTorch.
- GPU recomendadas: no se requiere GPU. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es sobrada; también funciona en CPU en milisegundos por secuencia.
- Cabe en cualquier GPU consumer e incluso en CPU y dispositivos embebidos.
- Opciones de despliegue: inferencia directa con PyTorch cargando `pihc_1_8m_trained.pth` vía `huggingface_hub.hf_hub_download` y `torch.load`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; el formato `.pth` y el tokenizador de caracteres propio no son directamente compatibles con esos runners sin conversión.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Dado el tamaño, se espera una latencia muy baja en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No hay modelos comparables documentados en la información proporcionada. Como referencia estructural, el modelo pertenece a la categoría de Transformers character-level de menos de 2 M de parámetros; cualquier comparación numérica con alternativas (por ejemplo, pequeños modelos subword) requeriría datos que no están disponibles.

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PIHC 1M v1.0 | 1,84 M | 128 caracteres | en, id | MIT | Hugging Face (`ElvanoSaputra12/PIHC_1M_v1.0`) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo extremadamente pequeño (1,84 M de parámetros): no puede sostener razonamiento, matemáticas, código ni consultas factuales complejas.
- Ventana de contexto de 128 caracteres: cualquier prompt o respuesta más largo se trunca o degrada; no es apto para conversaciones multi-turno largas.
- Tokenización a nivel de carácter: el vocabulario depende del dataset de entrenamiento, por lo que caracteres no vistos pueden provocar fallos o salidas incoherentes.
- Riesgo alto de alucinación y de generar texto incoherente fuera del formato `User:` / `PIHC:` para el que fue entrenado.
- Sesgos: no se documenta análisis de sesgos; al ser un modelo entrenado con un dataset propio pequeño y bilingüe, es probable que reproduzca sesgos y artefactos del corpus.
- Licencia MIT: permite uso comercial y modificación, siempre que se conserve el aviso de copyright y la licencia; no impone restricciones adicionales conocidas.
- Para producción: no se recomienda su uso en aplicaciones reales de atención al cliente, generación de contenido ni tareas críticas; su uso razonable es educativo y experimental.
- El repositorio tiene 0 descargas y 0 likes y un tamaño de 0,0 GB según los metadatos, lo que sugiere que el modelo es reciente y sin validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/ElvanoSaputra12/PIHC_1M_v1.0
- Dataset de entrenamiento: https://huggingface.co/datasets/ElvanoSaputra12/pihc-custom-dataset
- Perfil del autor: https://huggingface.co/ElvanoSaputra12
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
