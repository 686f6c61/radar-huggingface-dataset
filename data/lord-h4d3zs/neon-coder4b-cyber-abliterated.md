# Lord-H4D3ZS/neon-coder4b-cyber-abliterated

## Resumen

neon-coder4b-cyber-abliterated es un ajuste fino del modelo denso Qwen3.5-4B (4.205.751.296 parametros reales segun safetensors) desarrollado por el usuario Lord-H4D3ZS. El modelo esta orientado a generacion de codigo en Rust y desarrollo movil, asi como a tareas de seguridad autorizada (CTF, DFIR y research en entornos controlados). Se distribuye principalmente en formato GGUF cuantizado para poder ejecutarse en dispositivos con recursos limitados, incluidos telefonos moviles o equipos con 8 GB de RAM.

La innovacion principal declarada por el autor es una "abliteration" ligera: una ortogonalizacion biproyectada que preserva la norma aplicada sobre 28 proyecciones de atencion y MLP. Segun la model card, este metodo es de una sola pasada y solo elimina parcialmente los rechazos (refusals), por lo que el autor remite a otra variante (`neon-coder4b-heretic`) para un decensor mas agresivo.

El modelo es relevante para quienes necesitan un asistente de codigo pequeno, desplegable en local y con licencia Apache 2.0, especialmente en escenarios de ciberseguridad ofensiva autorizada donde los modelos alineados convencionales rechazan peticiones legitimas. Su tamano compacto y su empaquetado GGUF lo hacen adecuado para inferencia en CPU o GPUs de gama baja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5-4B) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (el ejemplo de la model card usa `-c 8192`) |
| Tipos de cuantizacion | Q3_K_M (2,30 GB), Q4_K_M (2,74 GB); otros no disponibles |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 5,0 GB; se mencionan safetensors para el conteo de parametros) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer denso de aproximadamente 4,2 mil millones de parametros. La model card no detalla la composicion del dataset de ajuste fino, el numero de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO. Los tags indican que el ajuste se centro en codigo Rust, desarrollo movil y seguridad autorizada.

La tecnica destacada es la abliteration: una ortogonalizacion biproyectada que preserva la norma, aplicada sobre 28 proyecciones de atencion y MLP. Segun el autor, se trata de un metodo de una sola pasada que solo elimina parcialmente los rechazos, lo que constituye una diferencia tecnica explicita frente a la variante `heretic`, que emplea Heretic con control de divergencia KL para llevar los rechazos cerca de cero. No se documentan otras innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y codigo, con enfasis declarado en Rust y desarrollo movil.
- Asistencia en tareas de ciberseguridad autorizada: CTF, DFIR y research en entornos controlados.
- Conversacion multi-turno (tag `conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Abliteration parcial: reduce algunos rechazos en prompts de ciberseguridad, aunque no los elimina por completo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Asistencia de codigo en Rust en local: el modelo puede autocompletar y revisar codigo Rust directamente en el portatil del desarrollador mediante llama.cpp o llama-server, sin depender de la nube, gracias a su tamano de 4B y sus cuantizaciones Q3/Q4.
- Desarrollo movil en dispositivo: al caber en telefonos o equipos con 8 GB de RAM, permite generar y explicar fragmentos de codigo Android/iOS en el propio dispositivo, util en entornos sin conectividad.
- Retos CTF: sirve para analizar binarios, explicar tecnicas de explotacion y generar scripts auxiliares en un contexto de competicion autorizado, donde los modelos alineados suelen rechazar peticiones.
- DFIR (respuesta a incidentes): puede ayudar a redactar y explicar comandos de analisis forense, interpretar artefactos y resumir hallazgos en un flujo de trabajo controlado.
- Laboratorios de seguridad docente: como modelo pequeno y de licencia Apache 2.0, es adecuado para desplegar en aulas o entornos de formacion donde se ensenan tecnicas ofensivas de forma etica y supervisada.
- Prototipado rapido de asistentes de codigo: su empaquetado GGUF y su compatibilidad con llama-server permiten montar un endpoint local compatible con la API de chat en minutos para pruebas de integracion.
- Inferencia en CPU o GPU de gama baja: con Q4_K_M (2,74 GB) puede ejecutarse en GPUs consumer con 4-6 GB de VRAM o incluso en CPU, lo que facilita despliegues de bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB con Q3_K_M y 3-3,5 GB con Q4_K_M, incluyendo overhead de contexto y cache KV.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (por ejemplo, RTX 3050, RTX 4060, GTX 1660); en gama profesional, A100 o H100 no son necesarias pero funcionan.
- Cabe en GPU consumer: si, en practicamente cualquier GPU dedicada moderna; tambien puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp / llama-server (comando de ejemplo en la model card con `-ngl 99 --jinja`), y por el formato GGUF tambien Ollama y otros runners compatibles; vLLM y TGI no estan confirmados para este artefacto GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| neon-coder4b-cyber-abliterated | 4,2B (denso) | no disponible | Apache 2.0 | GGUF | Ajuste en Rust/movil y seguridad; abliteration parcial |
| Qwen3.5-4B (base) | ~4B (denso) | no disponible | Apache 2.0 | safetensors, GGUF | Modelo base sin ajuste ni abliteration |
| neon-coder4b-heretic (mismo autor) | ~4B (denso) | no disponible | Apache 2.0 | GGUF | Variante con Heretic; rechazos cercanos a cero |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration es parcial: la model card advierte que pueden aparecer rechazos en prompts de ciberseguridad; para un decensor mas fuerte hay que usar la variante `-heretic`.
- Riesgo de alucinacion inherente a un modelo de 4B, especialmente en codigo y en detalles tecnicos de seguridad.
- Sesgos conocidos: no documentados en la informacion disponible.
- Idiomas soportados: no especificados; no se garantiza un buen rendimiento fuera de los idiomas del modelo base.
- Longitud de contexto: no documentada; el ejemplo de la model card usa 8192 tokens.
- Uso previsto restringido a seguridad autorizada (CTF, DFIR, research); el uso ofensivo sin autorizacion queda fuera del proposito declarado y puede tener implicaciones legales.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo tras la abliteration.
- El modelo tiene 0 likes y 739 descargas en el momento de la consulta, lo que indica poca validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Lord-H4D3ZS/neon-coder4b-cyber-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante heretic (referenciada en la model card): https://huggingface.co/Lord-H4D3ZS/neon-coder4b-heretic
