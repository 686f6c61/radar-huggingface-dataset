# langrad/smollm2-135m-8bit

## Resumen

`langrad/smollm2-135m-8bit` es una copia cuantizada a 8 bits del modelo instructivo SmolLM2-135M-Instruct, desarrollado originalmente por Hugging Face y redistribuido por Langrad. No se ha entrenado nada nuevo: el único cambio consiste en almacenar los pesos en 8 bits con un esquema de cuantización por bloques de 32 pesos que comparten un factor de escala, equivalente al formato Q8_0 de GGUF.

El objetivo es reducir el espacio en disco y en memoria de 269 MB a 145 MB (144.810.656 bytes para el archivo GGUF), de modo que el modelo pueda ejecutarse en ordenadores modestos y dentro del navegador mediante la aplicación de Langrad. Con 134.515.008 pesos, es un modelo de generación de texto conversacional orientado a prototipado rápido y ejecución en dispositivo (on-device).

Su relevancia radica en ser un ejemplo reproducible de cuantización a 8 bits con artefactos verificables por SHA-256 y con formato GGUF listo para Ollama, llama.cpp o LM Studio. No obstante, la propia model card advierte de que el modelo es muy pequeño y comete errores con frecuencia, por lo que solo resulta adecuado para primeras pruebas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-135M-Instruct; detalles finos no disponibles en la ficha) |
| Parametros totales | 134.515.008 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits con bloques de 32 pesos y una escala compartida por bloque (equivalente a Q8_0 en GGUF); pesos almacenados en safetensors de Langrad |
| Idiomas soportados | No disponibles en metadatos; la model card indica que funciona mejor en inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`smollm2-135m-8bit.gguf`) y safetensors en el layout propio de Langrad (`langrad/model.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de SmolLM2-135M-Instruct, un transformer decoder-only de 134.515.008 parámetros desarrollado por Hugging Face. Langrad no ha realizado entrenamiento ni ajuste alguno sobre el modelo base: se limitó a cuantizar los pesos de la versión `12fd25f77366fa6b3b4b768ec3050bf629380bac` a 8 bits.

El proceso de cuantización, implementado en la herramienta `langrad models shrink`, agrupa cada 32 pesos contiguos de una fila bajo una misma escala y representa cada peso como un entero de 8 bits multiplicado por dicha escala. Este esquema coincide con el layout Q8_0 de GGUF, de modo que el archivo GGUF y el archivo safetensors de Langrad contienen los mismos valores numéricos. Los archivos de `langrad/` usan un layout propietario que la librería Transformers no puede leer; para usar Transformers debe emplearse el modelo original.

## Capacidades

- Generación de texto conversacional en inglés (idioma principal según la model card).
- Formato de conversación instructiva heredado de SmolLM2-135M-Instruct, con plantilla de chat incluida en el `Modelfile` de Ollama.
- Generación de código básico: en las comprobaciones del autor escribió una función de Python correcta para calcular el cuadrado de un número, aunque la explicación posterior fue errónea.
- Respuestas factuales simples: en la prueba con Ollama respondió correctamente a la pregunta por la capital de Francia ("The capital of France is Paris.").
- Ejecución en dispositivo y en navegador a través de la web y la aplicación de Langrad.
- Tool calling, agentes, razonamiento multi-paso, visión o audio: no disponibles según la información proporcionada.

## Casos de uso

- Pruebas rápidas de pipeline de generación de texto en local: el GGUF de 145 MB se carga en Ollama o llama.cpp para validar plantillas de chat, tokenizadores y configuración de despliegue antes de pasar a modelos mayores.
- Ejecución en navegador con Langrad: el modelo está empaquetado para ejecutarse dentro de una página web en el dispositivo del usuario, útil para demostraciones sin servidor backend.
- Prototipado de asistentes conversacionales simples en inglés: las respuestas a preguntas factuales básicas permiten validar interfaces de chat y flujos de conversación con coste de infraestructura mínimo.
- Pruebas de humo en integraciones de aplicaciones de escritorio: la aplicación Langrad importa el modelo desde su manifiesto y permite comprobar el ciclo completo de descarga, verificación por SHA-256 y ejecución.
- Evaluación comparativa de cuantización: sirve como referencia 8 bits frente al original de 269 MB para medir el impacto en calidad y tamaño en tareas de generación de código sencillas.
- Generación de fragmentos de código elementales en entornos sin GPU: el archivo Q8_0 puede abrirse en LM Studio o llama.cpp para asistencia básica de autocompletado en scripts triviales, siempre con revisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta dos comprobaciones cualitativas en Ollama 0.40.26 sobre un Mac con chip M4: respuesta correcta sobre la capital de Francia y generación de una función Python correcta con explicación errónea. El autor indica además que no ha medido esta copia frente al original, y aporta como referencia indirecta el caso de Qwen3 1.7B: de 78 errores pequeños de Rust, el original resolvió 24, la copia en 8 bits 21 y la de 4 bits 16.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 145 MB de pesos en 8 bits, más la memoria de contexto y la sobrecarga del runtime (el dato exacto de VRAM no está disponible).
- GPU recomendadas: no hay recomendaciones específicas en la información; por tamaño, el modelo puede ejecutarse en CPU sin GPU dedicada.
- Cabe en cualquier GPU de consumo e incluso en equipos sin GPU; el autor lo ejecutó en un Mac con chip M4 mediante Ollama 0.40.26.
- Opciones de despliegue: Ollama (con el `Modelfile` incluido), llama.cpp, LM Studio y la aplicación o web de Langrad. Para Transformers debe usarse el modelo original, porque el safetensors de Langrad usa un layout incompatible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| langrad/smollm2-135m-8bit | 134.515.008 | No disponible | Apache-2.0 | GGUF (Q8_0) y safetensors propietario | Copia cuantizada a 8 bits de SmolLM2-135M-Instruct; 145 MB |
| HuggingFaceTB/SmolLM2-135M-Instruct | 134.515.008 | No disponible | Apache-2.0 | Transformers y safetensors estándar | Modelo original; 269 MB; plantilla de chat e integración estándar |
| Alternativas de tamaño similar | No disponible | No disponible | No disponible | No disponible | Sin datos en la información proporcionada |

## Limitaciones y advertencias

- El propio autor advierte de que los modelos pequeños afirman cosas erróneas con seguridad, también sobre programación; hay que verificar lo que importe.
- Una copia en menos bits responde algo peor que el original; el autor espera pérdida en este modelo basándose en la experiencia con Qwen3 1.7B.
- Mejor rendimiento en inglés; los idiomas soportados no están declarados en los metadatos.
- El safetensors de `langrad/` usa un layout propio de Langrad que Transformers no puede leer; para esa librería hay que usar el modelo original.
- La licencia Apache-2.0 se mantiene con la atribución a Hugging Face y la nota de cambio de Langrad en `LICENSE.txt`; se aplican las políticas de uso y límites del modelo original.
- Solo se probó el GGUF con Ollama; otros lectores como llama.cpp o LM Studio no se validaron formalmente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.
- Para entrenar no debe usarse esta copia: los bits perdidos en la cuantización no se recuperan.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/langrad/smollm2-135m-8bit
- Modelo original SmolLM2-135M-Instruct: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Web de Langrad: https://langrad.com
- Demostración en navegador: https://langrad.com/try/
- Aplicación de Langrad: https://uselangrad.github.io/langrad-app/
- Código fuente: https://github.com/useLangrad/langrad
- Modelo propio de Langrad: https://huggingface.co/langrad/langrad-tiny
- Imagen de portada: https://huggingface.co/langrad/smollm2-135m-8bit/resolve/main/assets/hero.png
