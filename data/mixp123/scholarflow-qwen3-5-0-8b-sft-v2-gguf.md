# mixp123/scholarflow-qwen3.5-0.8b-sft-v2-gguf

## Resumen

ScholarFlow Qwen3.5-0.8B SFT v2 es un modelo de traduccion especializado en la conversion de textos tecnicos del ingles al vietnamita, desarrollado por el usuario mixp123 mediante fine-tuning (SFT) sobre Qwen3.5-0.8B de Qwen. El modelo se distribuye en formato GGUF con cuantizacion Q4_K_M (535 MB) y esta pensado para ejecutarse de forma totalmente offline sobre CPU.

Su caso de uso principal es ScholarFlow, un lector de PDF de codigo abierto que traduce la pagina que se esta leyendo en tiempo real, lo que lo convierte en una solucion practica para leer libros tecnicos en vietnamita sin depender de servicios en la nube. Una caracteristica distintiva es que conserva intactos los marcadores en linea de formulas matematicas (`<m1/>`), referencias (`<r1/>`) y bloques de codigo (`<c1/>`), algo critico en documentacion tecnica.

Con 752,4 millones de parametros y una licencia Apache 2.0, es un modelo muy ligero y de uso sin restricciones practicas, relevante para desarrolladores que necesiten traduccion local, privada y de bajo consumo de recursos, aunque su tamano implica limites de calidad evidentes en tareas linguisticas complejas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura de la familia Qwen3.5, detalles no disponibles) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no se indica arquitectura MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | Ingles (entrada) y vietnamita (salida) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un modelo de la familia Qwen3.5 de Qwen basado en arquitectura transformer decoder-only. Sobre esa base se ha realizado un ajuste fino supervisado (SFT), version v2, orientado especificamente a la tarea de traduccion tecnica ingles-vietnamita. No se ha publicado informacion sobre el tamano del dataset de entrenamiento, su composicion ni sobre el uso de tecnicas posteriores como RLHF o DPO.

La innovacion principal es funcional: el modelo ha sido entrenado para preservar marcadores en linea de contenido no traducible (`<m1/>` para matematicas, `<r1/>` para referencias y `<c1/>` para codigo), lo que permite integrarlo en un pipeline de lectura de PDF tecnicos sin corromper formulas ni fragmentos de codigo. La model card indica que se recomienda ejecutarlo con `--reasoning-budget 0`, desactivando el razonamiento extendido propio de la familia Qwen3.5.

## Capacidades

- Traduccion de ingles a vietnamita, especializada en textos tecnicos y libros.
- Preservacion de marcadores en linea de matematicas, referencias y codigo dentro del texto traducido.
- Ejecucion offline sobre CPU, sin necesidad de GPU.
- Uso conversacional mediante llama.cpp (etiqueta de pipeline: translation).
- No hay indicios de capacidades de vision, audio, tool calling ni razonamiento agente habilitados en esta version cuantizada.

## Casos de uso

- Lectura de libros tecnicos en PDF: ScholarFlow traduce la pagina en curso al vietnamita en tiempo real sobre CPU, manteniendo formulas y codigo intactos gracias a los marcadores `<m1/>`, `<r1/>` y `<c1/>`.
- Traduccion offline y con privacidad: al ejecutarse localmente con llama.cpp, es adecuado para entornos sin conexion o con datos sensibles que no deban enviarse a APIs externas.
- Integracion en pipelines de traduccion tecnica: puede actuar como componente de traduccion automatica en herramientas de documentacion, con postprocesado sencillo sobre los marcadores preservados.
- Traduccion de documentacion de software: la preservacion de bloques de codigo(`<c1/>`) lo hace util para traducir README, guias y manuales con fragmentos de codigo incrustados.
- Despliegue en hardware de bajo consumo: con 535 MB en Q4_K_M, cabe en portatiles sin GPU dedicada y en dispositivos con RAM limitada.
- Prototipado de traductores especializados: al ser un fine-tune ligero con licencia Apache 2.0, sirve como base o referencia para crear traductores dominio-especifico sobre otros pares de idiomas.
- Asistencia en investigacion academica: lectura de papers y material tecnico en ingles para usuarios vietnamitas, dentro del proyecto ScholarFlow.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica cualitativamente que, al tratarse de un modelo de 0.8B, los errores de significado son mas frecuentes en negaciones y estructuras comparativas.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo esta disenado para inferencia en CPU. El archivo Q4_K_M ocupa 535 MB en disco.
- GPU recomendadas: no necesarias. Si se desea acelerar, cualquier GPU moderna compatible con llama.cpp (por ejemplo una RTX 3060 o superior) ejecutaria el modelo sin problema dado su tamano minimo.
- Consumer GPUs: cabe con holgura en practicamente cualquier GPU con 2 GB de VRAM o mas; el caso de uso previsto es CPU puro.
- Despliegue: llama.cpp (comando recomendado por el autor: `llama-server -m scholarflow-qwen3.5-0.8b-sft-v2-Q4_K_M.gguf --reasoning-budget 0 --cache-ram 0 --ctx-checkpoints 1`). No se menciona soporte para vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles; el proyecto ScholarFlow lo describe como capaz de traducir la pagina que se esta leyendo sobre CPU, lo que sugiere latencias interactivas, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| ScholarFlow Qwen3.5-0.8B SFT v2 | 752,4 M | en → vi | GGUF (Q4_K_M) | Apache 2.0 | Traduccion tecnica especializada |
| Qwen/Qwen3.5-0.8B (base) | 752,4 M | Multilingue (no disponible el detalle) | Safetensors | no disponible | Modelo base de proposito general |
| NLLB-200-distilled-600M (Meta) | 600 M | 200 idiomas | PyTorch/Safetensors | CC-BY-NC 4.0 (no comercial) | Traduccion multilingue generalista |

Frente a alternativas generalistas como NLLB-200-distilled-600M, este modelo esta especializado en un unico par (ingles-vietnamita) y en dominio tecnico, con la ventaja de una licencia Apache 2.0 plenamente comercial y un formato GGUF optimizado para CPU offline, a costa de cubrir un unico par de idiomas.

## Limitaciones y advertencias

- Al ser un modelo de 0.8B, la calidad de traduccion es limitada: la propia model card advierte que los errores de significado son mas frecuentes en negaciones y estructuras comparativas.
- Restringido al par ingles-vietnamita; no es util para otros idiomas ni para traduccion inversa (vietnamita-ingles), segun la informacion disponible.
- Longitud de contexto no publicada: en textos muy largos habra que verificar empiricamente el comportamiento con llama.cpp.
- Riesgo de alucinacion tipico de modelos pequeños de lenguaje, especialmente en terminologia tecnica poco frecuente.
- No hay benchmarks publicados que permitan comparar objetivamente su calidad frente a otros traductores; conviene evaluarlo antes de uso en produccion.
- Sesgos: no documentados; como todo modelo entrenado con datos sinteticos o de web, puede heredar sesgos del corpus original de Qwen3.5.
- Descargas y likes en Hugging Face: 0 en el momento de la ficha, lo que indica adopcion practicamente nula y ausencia de validacion comunitaria.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/mixp123/scholarflow-qwen3.5-0.8b-sft-v2-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Proyecto ScholarFlow (GitHub): https://github.com/vminh16/scholarflow
