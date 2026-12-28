# DUNZPRIME/ai-pertama-5b-flutter-merged

## Resumen

ai-pertama-5b-flutter-merged es un modelo de generacion de texto derivado de Qwen3-4B-Instruct-2507 (4.022.468.096 parametros segun los metadatos del Hub) al que se le ha aplicado un ajuste fino con LoRA especializado en desarrollo Flutter y Dart. El autor, DUNZPRIME, publica el resultado ya fusionado (merged) en pesos de 16 bits, de modo que la capacidad aprendida sobre Flutter queda integrada en los pesos densos del modelo base sin necesidad de cargar el adaptador por separado.

El modelo esta orientado a tareas de programacion de aplicaciones moviles con Flutter (Dart 3, Material 3) y declara soporte para indonesio e ingles. Su licencia es Apache 2.0, lo que facilita su uso comercial, y se distribuye en formato safetensors para transformers, con una variante GGUF publicada en un repositorio aparte para su ejecucion con llama.cpp en dispositivos con recursos limitados.

Es relevante porque ejemplifica el patron de especializacion vertical sobre modelos pequenos: en lugar de entrenar un modelo grande desde cero, se parte de un instructivo de 4B con licencia permisiva y se le añade conocimiento de dominio mediante LoRA, manteniendo un tamano de despliegue contenido (repo de 8,1 GB en 16 bits) apto para GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 (4,02B); 5,02B con el adaptador LoRA sin fusionar |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_M (repositorio GGUF aparte); pesos safetensors en 16 bits |
| Idiomas soportados | indonesio (id), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF disponible en repo separado |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de tipo denso, heredado de Qwen3-4B-Instruct-2507, con 4.022.468.096 parametros. Sobre esa base se entreno un adaptador LoRA de rango 484 (descrito en la model card como "LoRA Flutter 1B", con 1,00B de parametros adicionales) usando dos conjuntos de datos del propio autor: DUNZPRIME/ai-pertama-flutter-v2 y DUNZPRIME/ai-pertama-flutter-1m. El adaptador se fusiono posteriormente en los pesos del modelo base, por lo que el resultado final vuelve a ser un modelo denso de 4,02B con el conocimiento de Flutter integrado.

No se detallan en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta de los datasets ni si se aplicaron etapas de RLHF o DPO. La model card menciona que el modelo base es un instructivo (Instruct-2507) y que el ajuste se realizo con la libreria Unsloth, pero no se aportan hiperparametros de entrenamiento, tasas de aprendizaje ni detalles de la decodificacion.

## Capacidades

- Generacion de texto conversacional en indonesio e ingles, con plantilla de chat aplicada mediante `apply_chat_template`.
- Generacion de codigo Flutter y Dart: la model card cita Flutter estable mas reciente, Dart 3 y Material 3 como areas de especializacion.
- Resolucion de dudas de arquitectura de aplicaciones moviles, con ejemplos en la model card sobre widgets, gestion de estado con Riverpod y correccion de errores (bugfix).
- Capacidad de seguir instrucciones de sistema (rol de asistente de programacion senior), segun el ejemplo de uso incluido.
- No se documenta soporte explicito de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido en la informacion proporcionada.
- Etiquetas think: no se mencionan en la model card.

## Casos de uso

- Asistente de programacion Flutter en el editor: el modelo puede recibir un mensaje de sistema que lo fija como asistente senior y responder a peticiones de generacion de widgets, con temperatura baja (0,3 en el ejemplo de la model card) para reducir variabilidad en el codigo.
- Generacion de widgets y pantallas concretas: tal como muestra el ejemplo de la model card ("Buatkan widget tombol loading di Flutter"), el modelo produce fragmentos de Dart listos para integrar en una aplicacion.
- Gestion de estado con Riverpod: la model card incluye un prompt de prueba sobre conceptos de Riverpod, lo que indica que el ajuste cubre patrones de arquitectura y no solo sintaxis.
- Correccion de errores en codigo Dart: el tercer prompt de prueba de la model card es un bugfix, por lo que el modelo es adecuado para diagnosticar y parchear fallos en proyectos Flutter existentes.
- Soporte tecnico en indonesio: al declarar indonesio como idioma soportado, el modelo puede atender consultas de desarrollo en ese idioma sin traduccion intermedia, algo relevante para equipos de la region.
- Despliegue en movil o entornos sin GPU dedicada: la existencia de una variante GGUF Q4_K_M permite ejecutar el modelo con llama.cpp en portatiles o dispositivos con memoria limitada, segun indica la propia model card.
- Integracion en pipelines con transformers o vLLM: el formato safetensors y la compatibilidad declarada con text-generation-inference permiten servirlo mediante infraestructura estandar de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card unicamente referencia un archivo `test_results.json` con tres prompts de ejemplo (widget, concepto de Riverpod y bugfix), sin cifras comparativas ni metricas estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia en 16 bits: aproximadamente 8 GB solo para pesos (4,02B parametros a 2 bytes), mas overhead de activaciones y cache KV; el repositorio completo ocupa 8,1 GB.
- VRAM estimada con GGUF Q4_K_M: del orden de 2,5 a 3 GB para pesos, segun la cuantizacion de 4 bits con bloque K_M, mas cache KV.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, encaja en GPU de consumo con 8 GB o mas en 16 bits y en GPU con 4 GB o mas usando Q4_K_M.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superiores con pesos de 16 bits, y en tarjetas de 4 GB o superiores con la cuantizacion Q4_K_M.
- Opciones de despliegue: transformers, vLLM, llama.cpp (via repo GGUF) y text-generation-inference, segun los tags y la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ai-pertama-5b-flutter-merged | 4,02B (5,02B con LoRA sin fusionar) | no disponible | Apache 2.0 | Hugging Face, safetensors y GGUF |
| Qwen3-4B-Instruct-2507 (base) | 4,02B | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| Alternativas de mismo tamano especializadas en Flutter | no disponible | no disponible | no disponible | no disponible |

El unico comparable identificable en la informacion proporcionada es el modelo base Qwen3-4B-Instruct-2507, del que este modelo hereda arquitectura, tamano y licencia, diferenciandose por el ajuste LoRA en Flutter y por la publicacion de una variante GGUF. No se dispone de datos de rendimiento comparado entre ambos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documenta analisis de sesgos en la informacion proporcionada.
- Riesgo de alucinacion: no se aportan evaluaciones; como modelo de 4B especializado en codigo, la verificacion del codigo generado en compilacion y pruebas es responsabilidad del usuario.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada en la informacion disponible; los idiomas declarados son solo indonesio e ingles, por lo que el rendimiento en castellano no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene conservar los avisos de licencia y atribucion correspondientes.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta y fue creado y actualizado el mismo dia (28 de diciembre de 2026), por lo que carece de validacion comunitaria; los pesos publicados son de 16 bits y el repositorio pesa 8,1 GB; la cuantizacion GGUF se distribuye en un repositorio separado que debe verificarse antes de su uso.
- El nombre del modelo ("5B") refleja el tamano con el adaptador sin fusionar (5,02B), mientras que los pesos finales fusionados son de 4,02B; conviene tenerlo en cuenta al estimar requisitos de memoria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DUNZPRIME/ai-pertama-5b-flutter-merged
- Repositorio GGUF: https://huggingface.co/DUNZPRIME/ai-pertama-5b-flutter-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507
- Dataset: https://huggingface.co/datasets/DUNZPRIME/ai-pertama-flutter-v2
- Dataset: https://huggingface.co/datasets/DUNZPRIME/ai-pertama-flutter-1m
