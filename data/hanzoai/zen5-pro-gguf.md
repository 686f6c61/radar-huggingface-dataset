# hanzoai/zen5-pro-gguf

## Resumen
Zen 5 Pro (GGUF) es un repositorio de documentacion y metadatos especificados por Hanzo AI para su distribucion empresarial y agentica del modelo canonico `zenlm/zen5-pro-gguf`, orientada a Hanzo Cloud, `api.hanzo.ai` y `hanzo-engine`. El modelo se presenta como un finetune derivado de `DeepSeek-V4-Flash` segun la referencia ascendente indicada en el aviso del repositorio.

Es relevante advertir que este repositorio **no aloja archivos de pesos GGUF** en el momento de la publicacion: solo contiene documentacion, sumas SHA256 y avisos legales. Para pesos descargables de la familia Zen 5 (9B en formato MLX 4-bit) el autor redirige a `zenlm/zen5`. La licencia declarada es Apache-2.0.

La ficha se redacta con la informacion disponible; la mayoria de parametros tecnicos (arquitectura, contexto, cuantizaciones, idiomas) no estan publicados en la model card y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (referencia ascendente declarada: DeepSeek-V4-Flash) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (formato declarado en el nombre del repositorio); no se especifican variantes Q4/Q5/Q8 ni archivos de pesos |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (documentado); el repositorio no contiene archivos de pesos en la fecha de publicacion |

## Arquitectura y entrenamiento
No se publican detalles de arquitectura en la informacion disponible. La unica referencia tecnica es la del modelo ascendente `DeepSeek-V4-Flash`, junto con la relacion `base_model_relation: finetune` respecto a `zenlm/zen5-pro-gguf`. No hay datos sobre numero de tokens de entrenamiento, composicion del dataset, ni fases de RLHF/DPO.

El repositorio incluye un archivo `SHA256SUMS` para verificacion de integridad de ficheros y un `NOTICE` con atribucion al modelo ascendente. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa, atencion lineal o mecanismos MoE.

## Capacidades
- Generacion de texto: no documentada explicitamente, pero implicita en un modelo de lenguaje de la familia Zen 5.
- Razonamiento y codigo: no disponible en la informacion proporcionada.
- Matematicas: no disponible.
- Vision o audio: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: el repositorio se describe como distribucion orientada a entornos agenticos y empresariales (Hanzo Cloud, `hanzo-engine`), pero no se detallan capacidades tecnicas concretas.
- Capacidades multilingues: no disponible.
- Modo thinking u otras capacidades especiales: no disponible.

## Casos de uso
- Integracion en Hanzo Cloud: el repositorio esta pensado como distribucion de referencia para `api.hanzo.ai`; se usaria como fuente de metadatos y verificacion de integridad (`SHA256SUMS`) en el pipeline de despliegue del servicio.
- Despliegue via `hanzo-engine`: al declararse como edicion empresarial para este motor, encaja como endpoint de inferencia gestionado dentro de la plataforma Hanzo.
- Documentacion y auditoria de modelos: el repositorio sirve como ficha de especificacion y trazabilidad legal (LICENSE, NOTICE, referencia al modelo ascendente) para equipos de cumplimiento.
- Evaluacion previa a descarga: util para decidir si conviene adquirir los pesos GGUF reales una vez publicados, revisando licencia, atribucion y sumas de verificacion.
- Flujos agenticos empresariales: la orientacion "agentic distribution" sugiere su uso en pipelines de agentes dentro de Hanzo, aunque las capacidades concretas (tool calling, multi-step) no estan documentadas.
- Base para finetunes propios: al estar bajo Apache-2.0, el modelo puede servir como punto de partida para ajustes especificos de dominio, sujeto a las obligaciones de atribucion del `NOTICE`.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible (no se especifica tamano de parametros).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el formato es GGUF, compatible teoricamente con llama.cpp, Ollama y motores similares; sin embargo, al no haber archivos de pesos en el repositorio, no es desplegable directamente desde esta fuente.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|
| hanzoai/zen5-pro-gguf | no disponible | no disponible | Apache-2.0 | No (solo documentacion) |
| zenlm/zen5-pro-gguf | no disponible | no disponible | Apache-2.0 (segun este repo) | no disponible |
| zenlm/zen5 (9B MLX 4-bit) | 9B | no disponible | no disponible | Si |

No se dispone de modelos comparables adicionales en la informacion proporcionada. La unica alternativa citada por el propio autor es `zenlm/zen5` en formato MLX 4-bit con 9B de parametros.

## Limitaciones y advertencias
- El repositorio no contiene archivos de pesos GGUF: no puede usarse para inferencia directamente.
- No se publican datos de arquitectura, parametros, contexto ni idiomas: la evaluacion tecnica es imposible con la informacion actual.
- Riesgo de alucinacion: no evaluable sin datos de entrenamiento o benchmarks.
- Sesgos conocidos: no disponibles.
- La licencia Apache-2.0 permite uso comercial, pero exige conservar `LICENSE` y `NOTICE` con la atribucion al modelo ascendente.
- El modelo se declara derivado de `DeepSeek-V4-Flash`; conviene verificar las obligaciones de licencia del modelo ascendente real antes de produccion.
- Repositorio sin descargas ni likes en la fecha de publicacion (0/0), lo que sugiere un estado inicial o meramente documental.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/hanzoai/zen5-pro-gguf
- Modelo ascendente: https://huggingface.co/zenlm/zen5-pro-gguf
- Pesos Zen 5 9B (MLX 4-bit): https://huggingface.co/zenlm/zen5
- SHA256SUMS: https://huggingface.co/zenlm/zen5-pro-gguf/raw/main/SHA256SUMS
- NOTICE: https://huggingface.co/zenlm/zen5-pro-gguf/raw/main/NOTICE
- LICENSE: https://huggingface.co/zenlm/zen5-pro-gguf/raw/main/LICENSE
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Zoo Network: https://zoo.network
