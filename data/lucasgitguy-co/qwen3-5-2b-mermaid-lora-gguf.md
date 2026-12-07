# Lucasgitguy-co/Qwen3.5-2B-Mermaid-LoRA-GGUF

## Resumen

Qwen3.5-2B-Mermaid-LoRA-GGUF es un adaptador LoRA en formato GGUF para llama.cpp, publicado por el usuario Lucasgitguy-co, que especializa el modelo base Qwen3.5-2B en la generación de diagramas Mermaid a partir de texto o de imágenes de diagramas. No es un modelo completo, sino un delta de pesos de rango 8 y alpha 16 (186 capas del modelo de lenguaje) que se carga encima de un GGUF base de Qwen3.5-2B mediante el flag `--lora` de llama.cpp.

El interés práctico del artefacto es doble: por un lado, demuestra un flujo de conversión MLX → PEFT → GGUF LoRA reproducible; por otro, añade una capacidad muy concreta (image-to-Mermaid y text-to-Mermaid) a un modelo pequeño de 2B, ejecutable en hardware de consumo. El adaptador no modifica la torre de visión del modelo base, por lo que el soporte de imagen depende del `mmproj-F16.gguf` del repositorio unsloth.

La relevancia es de nicho: quien necesite convertir capturas de diagramas a código Mermaid en local, sin depender de API externas, dispone aquí de una receta verificada con llama.cpp 1.0.0 (build 12359). La licencia Apache-2.0 facilita su integración comercial, aunque el autor advierte que el adaptador se entrenó sobre la variante de 4 bits y su comportamiento puede diferir sobre otras cuantizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 8, alpha 16) sobre transformer Qwen3.5-2B con torre de visión |
| Parametros totales | 8.409.600 (adaptador LoRA; el modelo base no se incluye en el repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-2B) |
| Tipos de cuantizacion | LoRA en F16; el base admite GGUF (probado con Q4_K_M y F16) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (LoRA para llama.cpp); origen en MLX y PEFT |

## Arquitectura y entrenamiento

El adaptador se entrenó con MLX sobre la variante de 4 bits `mlx-community/Qwen3.5-2B-4bit`. Posteriormente se convirtió a PEFT mediante `mlx_lora_to_peft.py`, transponiendo `lora_a`/`lora_b` a `lora_A`/`lora_B`, fijando alpha = 2.0 × rank 8 = 16 y remapeando los nombres a `model.language_model.layers.*` de transformers. Finalmente, `convert_lora_to_gguf.py` (checkout `1b6935b`) lo convirtió a GGUF contra `Qwen/Qwen3.5-2B` revisión `15852e8`.

El adaptador cubre 186 capas del modelo de lenguaje, incluidas las capas de atención lineal (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj`), y no toca la torre de visión. La validación del autor comprobó que base F16 + LoRA produce exactamente el mismo texto greedy que un modelo fusionado a mano (W + 2·B·A) en tres prompts Mermaid de 80 tokens. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de código Mermaid a partir de instrucciones de texto (diagramas de flujo, `graph TD`, etc.).
- Conversión de imágenes de diagramas a Mermaid, siempre que se cargue el `mmproj-F16.gguf` del repo unsloth y se use `llama-mtmd-cli` con `--mmproj` y `--image`.
- Integración con llama.cpp mediante `--lora` y plantilla `--jinja`.
- Compatibilidad con cuantizaciones del base distintas de la de entrenamiento (probado en Q4_K_M y F16).
- Capacidades generales del base Qwen3.5-2B (texto, visión) potencialmente preservadas, aunque el adaptador está orientado a Mermaid.
- Sin soporte documentado de tool calling, agentes o modo thinking específico del adaptador.

## Casos de uso

- Documentación técnica automatizada: generar bloques Mermaid para READMEs y wikis a partir de una descripción textual del flujo, cargando el LoRA sobre Q4_K_M en un portátil con llama.cpp.
- Digitalización de diagramas en papel o capturas: usar `llama-mtmd-cli` con `--mmproj` y `--image` para convertir una foto de un flowchart en código `graph TD` editable.
- Pipelines de CI/CD de documentación: ejecutar el modelo en un runner con llama.cpp para regenerar diagramas Mermaid cuando cambie el código y validar el resultado con el parser de Mermaid.
- Herramientas internas de diseño: integrar el adaptador en un editor que traduzca bocetos de arquitectura a Mermaid para revisión posterior por un humano.
- Enseñanza de diagramación: asistente local que explica y produce sintaxis Mermaid sin enviar datos a servicios externos, gracias a la licencia Apache-2.0 y a la ejecución en CPU/GPU de consumo.
- Prototipado rápido de asistentes image-to-text especializados: servir de base para comparar la calidad del LoRA frente al base sin adaptador en tareas de conversión de diagramas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo documenta pruebas cualitativas: equivalencia exacta entre base F16 + LoRA y modelo fusionado a mano en tres prompts de 80 tokens, carga sin errores sobre Q4_K_M y conversión correcta de una imagen Start → Process → End a `graph TD`.

## Requisitos de hardware

- El adaptador pesa 0,017 GB en F16, por lo que el requisito real lo marca el modelo base Qwen3.5-2B.
- VRAM estimada: aproximadamente 1,5-2 GB para el base en Q4_K_M más el `mmproj` si se usa visión; en F16, en torno a 4-5 GB.
- Cabe en GPU de consumo como RTX 3060, RTX 4060 o superiores; también es viable en CPU con llama.cpp.
- Despliegue mediante llama.cpp (`llama-cli`, `llama-mtmd-cli`); no se documenta soporte en vLLM, TGI, Ollama u otros motores.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-Mermaid-LoRA-GGUF | 8,4 M (adaptador) sobre base 2B | no disponible | Mermaid text/image-to-text | apache-2.0 | GGUF para llama.cpp |
| Qwen/Qwen3.5-2B (base) | 2B aprox. | no disponible | Multimodal general | apache-2.0 | safetensors, GGUF (unsloth) |
| Lucasgitguy-co/Qwen3.5-2B-Mermaid-MLX-LoRA | no disponible | no disponible | Mermaid, formato MLX | apache-2.0 | MLX |

## Limitaciones y advertencias

- El adaptador se entrenó sobre la variante de 4 bits; sobre F16 u otras cuantizaciones el autor advierte que la salida puede diferir de la observada en entrenamiento.
- No modifica la torre de visión: el soporte de imagen depende del `mmproj-F16.gguf` del repo unsloth y de `llama-mtmd-cli`.
- Solo declara idioma inglés (`en`); no hay evidencia de calidad en castellano.
- Especialización estrecha en Mermaid: puede degradar el rendimiento general del base en otras tareas.
- Riesgo de alucinación en la sintaxis Mermaid y en la interpretación de diagramas ambiguos; se recomienda validación automática del código generado.
- Requiere una versión reciente de llama.cpp (probado con 1.0.0, build 12359) y el flag `--jinja`.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el adaptador; conviene revisar también la licencia del base Qwen3.5-2B.
- Sin benchmarks publicados ni métricas de sesgo; no apto para decisiones críticas sin evaluación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/Qwen3.5-2B-Mermaid-LoRA-GGUF
- Adaptador origen en MLX: https://huggingface.co/Lucasgitguy-co/Qwen3.5-2B-Mermaid-MLX-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- GGUF base probado (unsloth): https://huggingface.co/unsloth/Qwen3.5-2B-GGUF
- Herramienta de calibración: https://github.com/Gitguy268/lvw-calibrate
