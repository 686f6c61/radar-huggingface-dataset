# anto18671/lumenspark-instruct

## Resumen

Lumenspark-Instruct es la variante ajustada para instrucciones y conversacion del modelo base anto18671/lumenspark, un transformer pequeno de 112,5 millones de parametros desarrollado por el usuario anto18671. El modelo emplea capas factorizadas de bajo rango (low-rank) en lugar de proyecciones densas, una tecnica inspirada en Linformer que reduce el coste computacional de la atencion. Fue entrenado sobre el conjunto SmolTalk (configuracion `all`) durante una epoca, con la perdida calculada unicamente sobre los turnos del asistente.

Con una ventana de contexto de solo 768 tokens y un vocabulario GPT-2 BPE de 50.257 entradas, el modelo esta pensado para experimentacion, prototipado rapido y despliegue en entornos con recursos muy limitados (CPU o GPU de gama baja). Su licencia MIT y su formato safetensors con codigo personalizado (`custom_code`) lo hacen facil de integrar en pipelines propios, aunque su tamano y contexto lo descartan para tareas de produccion que requieran razonamiento complejo o conversaciones largas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas factorizadas de bajo rango (inspirada en Linformer) |
| Parametros totales | 112.500.817 (~112,5 M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 768 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en float32) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (con `custom_code`) |

Hiperparametros adicionales de la model card: 8 capas (`depth`), dimension de embedding 768, 12 cabezas de atencion, dimension de bajo rango 256, dimension de proyeccion `k` 384, vocabulario GPT-2 BPE de 50.257 tokens, pesos en float32.

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer de tipo decoder con atencion factorizada de bajo rango: en lugar de proyectar las claves y valores a la dimension completa de embedding, se proyectan a una dimension reducida (`rank` = 256) y a una dimension de proyeccion (`k` = 384), lo que reduce el coste de la atencion cuadratica. El modelo tiene 8 capas, 12 cabezas de atencion y una dimension de embedding de 768, con un vocabulario GPT-2 BPE de 50.257 tokens.

El ajuste de instrucciones se realizo sobre el dataset `HuggingFaceTB/smoltalk` (configuracion `all`) durante 1 epoca, con secuencias truncadas a 768 tokens por la derecha. La perdida se calculo solo sobre los tokens del asistente, enmascarando los turnos de sistema, usuario y las cabeceras de rol. Se optimizo con AdamW (learning rate 5e-5, schedule coseno, 3% de warmup, weight decay 0.01, gradient clipping 1.0), batch efectivo de 96 (12 por dispositivo x 8 pasos de acumulacion) y precision mixta bf16. Se selecciono el checkpoint con menor perdida de evaluacion sobre un subconjunto aleatorio de 2.000 conversaciones del split de test.

## Capacidades

- Generacion de texto conversacional en ingles con formato de roles (`### System:`, `### User:`, `### Assistant:`).
- Ajuste para instrucciones y chat multi-turno, aunque limitado a conversaciones de hasta 768 tokens.
- Razonamiento basico y respuesta a preguntas sencillas; no se ha entrenado especificamente para matematicas avanzadas ni codigo.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni razonamiento multi-paso estructurado.
- Capacidades multilingues limitadas al ingles (unico idioma declarado).
- No incluye modo de pensamiento (thinking mode), vision, audio ni otras modalidades.
- Chat template disponible en `tokenizer_config.json` para construir prompts con `apply_chat_template`.

## Casos de uso

- Prototipado de chatbots de dominio cerrado: el modelo puede gestionar conversaciones cortas de una o dos interacciones en ingles gracias a su formato de roles y a su chat template, adecuado para validar interfaces de chat antes de escalar a modelos mayores.
- Experimentacion academica con arquitecturas de bajo rango: util para comparar el rendimiento de capas factorizadas frente a transformers densos de tamano similar en tareas de instruccion.
- Despliegue en entornos sin GPU: con 112,5 M de parametros en float32 (unos 450 MB de pesos) puede ejecutarse en CPU para demos locales o pruebas unitarias de pipelines de generacion.
- Generacion de respuestas en asistentes embebidos: su huella de memoria reducida permite integrarlo en aplicaciones de escritorio o moviles con recursos limitados para tareas de generacion de texto breve.
- Evaluacion de tecnicas de cuantizacion: al ser un modelo pequeno y con licencia MIT, sirve como banco de pruebas para medir el impacto de cuantizaciones en calidad y latencia antes de aplicarlas a modelos mayores.
- Educacion y formacion: ejemplo didactico completo (codigo en GitHub, script de entrenamiento `instruct.py`, dataset publico) para ensenar el flujo de ajuste de instrucciones de un transformer pequeno.
- Generacion de texto auxiliar en pipelines de datos: puede producir resumenes o respuestas breves en ingles dentro de procesos batch donde no se requiera alta precision factual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 450 MB solo para los pesos, mas overhead de activaciones y cache KV (contexto maximo de 768 tokens, muy reducido).
- En cuantizacion a 8 bits o 4 bits (no publicada oficialmente, pero aplicable con herramientas estandar): el modelo cabria en menos de 200 MB, aunque la model card solo distribuye pesos en float32.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, incluso iGPU con suficiente memoria) es mas que suficiente; tambien funciona en CPU.
- Cabe holgadamente en cualquier GPU consumer, incluidas GTX 1650 o inferiores con 4 GB de VRAM.
- Opciones de despliegue: el modelo requiere `custom_code` (paquete `lumenspark` via `pip install lumenspark`), por lo que no es compatible directamente con vLLM, llama.cpp u Ollama sin conversion previa a formatos estandar. El uso documentado es mediante la clase `LumensparkModel` de PyTorch.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Lumenspark-Instruct | 112,5 M | 768 tokens | Ingles | MIT | Capas de bajo rango, `custom_code`, requiere paquete `lumenspark` |
| GPT-2 (124 M) | 124 M | 1.024 tokens | Ingles | MIT | Modelo denso clasico, ampliamente soportado por vLLM, llama.cpp, etc. |
| SmolLM-135M-Instruct | 135 M | 2.048 tokens | Ingles | Apache 2.0 | Transformer denso, soporte estandar en herramientas de inferencia |
| Qwen2.5-0.5B-Instruct | 494 M | 32.768 tokens | Multilingue | Apache 2.0 | Mayor contexto y capacidades, pero 4x mas parametros |

Lumenspark-Instruct se posiciona en la misma liga de modelos ultrapequenos que GPT-2 y SmolLM-135M, con la particularidad de su arquitectura de bajo rango y su contexto mas corto (768 tokens frente a 1.024 o 2.048 de sus alternativas).

## Limitaciones y advertencias

- Modelo pequeno (112,5 M) con ventana de contexto muy corta (768 tokens): las conversaciones largas se truncan por la derecha.
- Puede producir hechos incorrectos, errores de razonamiento y repeticiones; la propia model card advierte de no confiar en su salida para nada importante.
- Sin alineacion de seguridad mas alla de lo que aporta el dataset SmolTalk; no se garantiza un comportamiento seguro ante prompts adversarios.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Requiere `custom_code` y el paquete `lumenspark` para cargar el modelo, lo que limita la compatibilidad con ecosistemas de inferencia estandar (vLLM, llama.cpp, Ollama, TGI) sin conversion.
- Licencia MIT: permite uso comercial, pero el modelo no ofrece garantias de calidad para produccion.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de su rendimiento frente a alternativas.
- El modelo fue creado en diciembre de 2026 segun los metadatos del Hub; verificar la vigencia de los enlaces y del paquete antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anto18671/lumenspark-instruct
- Modelo base: https://huggingface.co/anto18671/lumenspark
- Repositorio de codigo: https://github.com/anto18671/lumenspark
- Script de ajuste de instrucciones: https://github.com/anto18671/lumenspark/blob/main/instruct.py
- Dataset SmolTalk: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- Patrocinador del entrenamiento: https://www.runpod.io
