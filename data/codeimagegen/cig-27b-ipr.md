# CodeImageGen/CIG-27B-IPR

## Resumen

Pictor-27B (publicado en Hugging Face como CodeImageGen/CIG-27B-IPR) es un modelo de generacion de imagen basado en codigo: en lugar de producir pixeles directamente, escribe programas JavaScript que, al renderizarse en un Chrome headless, generan la imagen solicitada. Lo desarrolla el equipo CodeImageGen y parte del modelo base Qwen/Qwen3.8-27B, sobre el que se aplica un ajuste fino supervisado (SFT) seguido de optimizacion con GRPO usando una recompensa conjunta de programa e imagen (IPR, image+program reward).

El modelo resuelve el problema de la sintesis de imagen mediante codigo ejecutable, una alternativa a los modelos de difusion que permite control programatico, editabilidad y trazabilidad del resultado. Con 26.895.998.464 parametros (aproximadamente 27B) y pesos en safetensors, se distribuye bajo licencia Apache-2.0, la misma del modelo base.

Es relevante ahora porque acompana a un paper (arXiv:2612.02434) que propone un benchmark y recompensas mejoradas para la generacion de imagen basada en codigo, e incluye una cabeza MTP opcional para decodificacion especulativa. El repo ocupa 54,7 GB y acumula 1029 descargas y 10 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B, tag qwen3_5_text); genera programas JavaScript |
| Parametros totales | 26.895.998.464 (aproximadamente 27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en fp16, merged) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (incluye model-mtp.safetensors como cabeza MTP opcional) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3.8-27B, un transformer de aproximadamente 27B parametros. El ajuste consta de dos fases: primero SFT sobre programas profesor (el dataset asociado es Pictor-SFT-35k, con 35.000 ejemplos) y despues GRPO con una recompensa IPR que combina la calidad del programa generado con la de la imagen renderizada. La model card indica que los pesos publicados corresponden al paso 250 de GRPO, en fp16 y fusionados (merged).

La innovacion principal es el paradigma de salida: el modelo emite codigo JavaScript que se ejecuta en un Chrome headless para producir la imagen, lo que hace la generacion inspeccionable y modificable. Ademas, se incluye una cabeza MTP (multi-token prediction) opcional para decodificacion especulativa, que puede acelerar la inferencia. No se detalla la composicion del dataset de entrenamiento ni el uso de RLHF/DPO mas alla del GRPO descrito.

## Capacidades

- Generacion de imagen mediante programas JavaScript a partir de un prompt de texto.
- Generacion de codigo JavaScript orientado a dibujo y renderizado grafico.
- Conversacional (tag conversational) y compatible con endpoints (endpoints_compatible).
- Decodificacion especulativa opcional mediante la cabeza MTP incluida.
- Razonamiento de varios pasos implicito en la construccion del programa.
- Soporte de tool calling / function calling: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Generacion de ilustraciones programaticas: el modelo escribe un programa JavaScript que se renderiza en Chrome headless para obtener la imagen, util cuando se necesita un resultado reproducible y versionable.
- Prototipado de graficos para web: se puede integrar el JavaScript generado directamente en un front-end, ya que el artefacto intermedio es codigo ejecutable en navegador.
- Edicion y control fino de imagenes: al ser codigo, el resultado se puede modificar manualmente (colores, formas, capas) sin regenerar desde cero.
- Investigacion en generacion de imagen basada en codigo: sirve como baseline frente a los modelos de difusion y para reproducir los resultados del paper asociado.
- Generacion de diagramas y figuras tecnicas: apropiado para esquemas simples donde el control estructural importa mas que el fotorrealismo.
- Evaluacion de recompensas IPR: util para experimentar con el esquema de recompensa programa+imagen en pipelines de RL.
- Servicio de generacion de imagen por API: desplegable con transformers y compatible con endpoints, renderizando el programa en un servicio aparte.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los de GenEval2:

| Benchmark | Metrica | Valor |
|---|---|---|
| GenEval2 | GM | 49.5 |
| GenEval2 | AM | 77.4 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 54 GB solo para pesos (27B x 2 bytes), mas overhead de activaciones y cache KV.
- GPU recomendadas: A100 80 GB o H100 80 GB para fp16 sin cuantizar; multiples GPU para mayor margen.
- Cabe en GPU de consumo: no en fp16; requeriria cuantizacion (no se documentan pesos cuantizados oficiales) o descarga por capas.
- Opciones de despliegue: transformers (libreria declarada); vLLM, llama.cpp, Ollama o TGI no estan confirmados en la informacion disponible.
- El pipeline requiere ademas un renderizador Chrome headless y el entorno del repositorio (aun no publicado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pictor-27B (CIG-27B-IPR) | aproximadamente 27B | no disponible | Imagen via codigo JavaScript | Apache-2.0 | Hugging Face |
| Pictor-9B | aproximadamente 9B | no disponible | Imagen via codigo JavaScript | no disponible | Hugging Face |
| Pictor-27B-SFT | aproximadamente 27B | no disponible | Imagen via codigo (solo SFT) | no disponible | Hugging Face |
| Modelos de difusion texto-a-imagen | variable | variable | Pixeles directos | variable | variable |

La comparacion con modelos de difusion no puede cuantificarse porque no hay datos de benchmarks comunes en la informacion disponible.

## Limitaciones y advertencias

- Depende de un renderizador Chrome headless y del entorno del repositorio, que aun no esta publicado ("coming soon"), lo que dificulta la reproducibilidad inmediata.
- La calidad de la imagen esta acotada por lo que un programa JavaScript puede dibujar; el fotorrealismo no es su objetivo.
- Riesgo de alucinacion en el codigo generado: programas invalidos o que no renderizan correctamente.
- No se documentan sesgos conocidos ni cobertura de idiomas.
- No se especifica la longitud de contexto, lo que limita la planificacion en produccion.
- La licencia Apache-2.0 permite uso comercial, pero al ser una version modificada de Qwen3.8-27B conviene revisar las condiciones del modelo base.
- Los resultados de GenEval2 (GM 49.5, AM 77.4) son el unico dato de rendimiento; no hay validacion independiente en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CodeImageGen/CIG-27B-IPR
- Paper: https://arxiv.org/abs/2612.02434
- Pagina del proyecto: https://codeimagegen.github.io
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Ablacion IR: https://huggingface.co/CodeImageGen/Pictor-27B-ablation-IR
- Ablacion PR: https://huggingface.co/CodeImageGen/Pictor-27B-ablation-PR
- Ablacion avgR: https://huggingface.co/CodeImageGen/Pictor-27B-ablation-avgR
- Version SFT: https://huggingface.co/CodeImageGen/Pictor-27B-SFT
- Pictor-9B: https://huggingface.co/CodeImageGen/Pictor-9B
- Pictor-9B-SFT: https://huggingface.co/CodeImageGen/Pictor-9B-SFT
- Dataset Pictor-SFT-35k: https://huggingface.co/datasets/CodeImageGen/Pictor-SFT-35k
