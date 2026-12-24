# larql/tinystories-33m

## Resumen

`larql/tinystories-33m` es un contenedor VINDEX3 del modelo `roneneldan/TinyStories-33M`, un transformer tipo GPT-Neo de 33 millones de parámetros entrenado por Ronen Eldan y Yuanzhi Li sobre historias sintéticas cortas en inglés. El contenedor lo publica el usuario `larql` para el runtime LARQL (versión 0.7.0 o superior), que expone los pesos originales convertidos de `.bin` de PyTorch a safetensors sin modificar ningún valor, junto con la estructura del modelo como un grafo ejecutable e inspeccionable.

El interés de esta ficha no está en la calidad lingüística del modelo (es un modelo base de escala mínima, entrenado con vocabulario infantil restringido y sin plantilla de chat), sino en su utilidad como banco de pruebas para análisis mecanístico: LQL capture e intervenciones sobre las activaciones, ejecución en CPU y trazabilidad de pesos mediante digests de procedencia.

Es relevante ahora porque permite experimentar con técnicas de interpretabilidad y edición de modelos sobre un modelo que cabe en 0,3 GB de repositorio, en cualquier portátil, sin GPU y con pesos verificables bit a bit frente al original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-Neo (transformer causal decoder-only) |
| Parametros totales | 33 millones (33M, según el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no se indica en la información proporcionada) |
| Tipos de cuantizacion | no disponible como cuantización; el contenedor conserva los pesos originales y ofrece un backend `metal-lowered-f16` que redondea a 16 bits |
| Idiomas soportados | inglés (implícito en el corpus TinyStories; no se declara lista de idiomas en los metadatos) |
| Licencia | MIT |
| Formato de pesos | safetensors (conversión desde `.bin` de PyTorch), empaquetados como contenedor VINDEX3 |

## Arquitectura y entrenamiento

El modelo subyacente es `roneneldan/TinyStories-33M`, un transformer decoder-only de la familia GPT-Neo con 33 millones de parámetros. Fue entrenado sobre TinyStories, un corpus sintético de historias cortas generadas con un vocabulario deliberadamente reducido, con el objetivo de demostrar que un modelo de tamaño muy pequeño puede adquirir fluidez y coherencia narrativa básica cuando la distribución de datos es lo bastante simple.

El paquete de `larql` no reentrena el modelo: lo repaqueta. La conversión parte del commit `roneneldan/TinyStories-33M@2ad0a164221b7c4d21cac7c46aec74f6f98dbfc8`, traslada los pesos de `.bin` a safetensors sin alterar valores y añade la estructura como grafo ejecutable. La verificación y los digests de integridad se documentan en `PROVENANCE.md`. No se dispone de información sobre número de tokens de entrenamiento, composición detallada del dataset ni uso de RLHF o DPO; el modelo base es de tipo base, sin ajuste de instrucciones.

## Capacidades

- Generación de texto autoregresiva por continuación de secuencia (modelo base, sin plantilla de chat).
- Captura de activaciones mediante LQL (`LQL capture`) e intervenciones sobre el grafo del modelo.
- Ejecución en CPU a través del comando `larql run hf://larql/tinystories-33m "<prompt>"`.
- Ejecución en Apple Silicon desde identificadores de token con el backend `--backend metal-lowered-f16`, que redondea los pesos a 16 bits.
- Inspección estructural del modelo: los pesos y la topología son accesibles como grafo, lo que habilita análisis mecanístico.
- No soporta tool calling, function calling, razonamiento multi-paso, visión, audio ni modo de pensamiento; no consta ningún tipo de capacidad multilingüe.
- Nota: en v0.7.0 la ruta `larql run --metal` no está soportada y rechaza GPT-Neo con un motivo explícito.

## Casos de uso

- Análisis mecanístico de circuitos: el grafo ejecutable permite inspeccionar y capturar activaciones capa a capa en un transformer real de 33M, suficiente para localizar cabezas de atención o componentes responsables de rasgos concretos sin coste de GPU.
- Intervenciones de edición de activaciones en investigación: LQL permite ablate o modificar estados intermedios para estudiar causalidad, con la ventaja de que los checksums de provenencia garantizan que los pesos son los del modelo original.
- Validación de pipelines de interpretabilidad: al correr en CPU y ocupar 0,3 GB, sirve como caso de prueba determinista y reproducible en tests de regresión de herramientas de análisis antes de escalar a modelos mayores.
- Docencia y formación en transformers: el modelo aprende y reproduce estructuras narrativas simples en inglés, lo que lo hace adecuado para ilustrar tokenización, probabilidades de continuación y atención en un entorno de laboratorio controlado.
- Verificación de integridad de conversiones de formato: el contenedor documenta digests y verificación en `PROVENANCE.md`, útil como referencia para auditar pipelines de conversión `.bin` a safetensors en otros modelos.
- Pruebas de backend y regresiones de runtime: con un error máximo en log-probabilidad de 2,6e-2 sobre 300 tokens en el backend `metal-lowered-f16`, permite validar regresiones numéricas del runtime LARQL en Apple Silicon.
- Ejecución offline en entornos sin acelerador: al no requerir GPU, encaja en estaciones de trabajo con CPU o en contenedores limitados para prototipos y demos de continuación de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no requerido GPU; el modelo corre en CPU. El repositorio pesa 0,3 GB, lo que da un orden de magnitud del almacenamiento y del pico de memoria en fp32 (unos 132 MB solo de pesos, más activaciones y overhead del runtime).
- GPU recomendadas: no se especifican; la ruta documentada es CPU.
- Consumer GPU: no aplica como requisito; el paquete está pensado para ejecución en CPU y, en Apple Silicon, para el backend `metal-lowered-f16` desde token ids.
- Despliegue: runtime LARQL v0.7.0 o superior (`larql run hf://larql/tinystories-33m ...`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.
- Restricción conocida: `larql run --metal` no funciona con GPT-Neo en v0.7.0; en Apple Silicon debe usarse la ruta `vindex3 exec --backend metal-lowered-f16` partiendo de token ids.
- Error numérico del backend de 16 bits: 2,6e-2 de error máximo en log-probabilidad medido sobre 300 tokens (dato del autor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `larql/tinystories-33m` | 33M | no disponible | VINDEX3 + safetensors, LARQL (CPU) | MIT | Hugging Face, library `larql` |
| `roneneldan/TinyStories-33M` | 33M | no disponible | Pesos PyTorch `.bin`, transformers | MIT | Hugging Face, pesos originales |
| `roneneldan/TinyStories-8M` | 8M | no disponible | Pesos PyTorch | MIT | Hugging Face, no verificado en esta búsqueda |
| `roneneldan/TinyStories-1M` | 1M | no disponible | Pesos PyTorch | MIT | Hugging Face, no verificado en esta búsqueda |

La diferencia relevante entre el contenedor de `larql` y el original de `roneneldan` no es de parámetros ni de contexto, sino de formato de ejecución: VINDEX3 ofrece grafo inspeccionable, capturas LQL e intervenciones, y no una API de transformers estándar.

## Limitaciones y advertencias

- Es un modelo base: completa texto y no tiene plantilla de chat ni ajuste de instrucciones, por lo que responde a comandos conversacionales de forma degradada.
- Dominio estrecho: entrenado con historias sintéticas en inglés de vocabulario restringido; el conocimiento del mundo, el razonamiento factual y el multilingüismo son esencialmente inexistentes. Cualquier pregunta de cultura general produce continuaciones narrativas plausibles pero sin base factual (riesgo alto de alucinación en ese uso).
- Licencia MIT del modelo base, sin restricciones documentadas para uso comercial; el contenedor repaqueta los mismos pesos bajo la misma licencia.
- La ruta `larql run --metal` no está soportada para GPT-Neo en v0.7.0; requiere LARQL v0.7.0 o superior y, en Apple Silicon, la ruta alternativa desde token ids.
- El backend `metal-lowered-f16` introduce redondeo a 16 bits con un error máximo de log-probabilidad de 2,6e-2 sobre 300 tokens: no es adecuado cuando se necesita equivalencia numérica exacta con los pesos originales.
- El repositorio no declara pipeline ni lista de idiomas; la longitud de contexto no está documentada en la información disponible.
- Advertencia de reproducibilidad: los pesos se derivan del commit `2ad0a164221b7c4d21cac7c46aec74f6f98dbfc8` del modelo base; otras revisiones del original no están cubiertas por los digests publicados.

## Enlaces

- Contenedor en Hugging Face: https://huggingface.co/larql/tinystories-33m
- Modelo base: https://huggingface.co/roneneldan/TinyStories-33M
- LARQL (runtime): https://github.com/chrishayuk/larql
- VINDEX3: https://vindex3.org
- Procedencia y digests: https://huggingface.co/larql/tinystories-33m/blob/main/PROVENANCE.md
