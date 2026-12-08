# Coldstack/social-captions-v1-9b

## Resumen

`social-captions-v1-9b` es un adaptador LoRA publicado por Coldstack sobre el modelo base `Qwen/Qwen3.5-9B`, especializado en la generación de publicaciones para redes sociales (LinkedIn, X, Instagram y Facebook) en cuatro voces de marca distintas: sanidad cercana, B2B técnico, coaching energético y comunicación directa de fundador. No es un modelo completo, sino un cartucho LoRA de 64,5 MB en formato GGUF que se carga junto al modelo base cuantizado (`Qwen3.5-9B-Q4_K_M.gguf`) mediante `llama-server --lora` o el cargador propietario `cold-serve`.

El adaptador se entrenó con un conjunto sintético de 320 captions originales (80 por plataforma), complementado con 160 pares de preferencia DPO equilibrados en longitud, y se distribuye bajo licencia Apache-2.0 con firma Ed25519. Su propuesta de valor es un ajuste fino barato y verificable para equipos de marketing que necesitan copy nativo por plataforma sin depender de APIs cerradas.

La relevancia actual radica en su enfoque de empaquetado: un cartucho firmado, con recibo de evaluación reproducible y métricas de calidad de copy (ausencia de em-dashes, variabilidad de ritmo, cero n-gramas repetidos). El modelo base Qwen3.5-9B aporta la ventana de contexto y el conocimiento general; el LoRA solo modula el estilo y el formato de salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer Qwen3.5-9B (DeltaNet híbrido en el base) |
| Parametros totales | 32.243.712 (adaptador LoRA, safetensors reportado); el base Qwen3.5-9B no se incluye |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (configurado en el quickstart con `-c 8192`; el máximo del base no se detalla) |
| Tipos de cuantizacion | El adaptador se distribuye en GGUF F16 (304 tensores F16); el base se usa en Q4_K_M |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas; las evaluaciones incluyen una prueba de deriva a idiomas no latinos con resultado 0,0 %) |
| Licencia | Apache-2.0 (`commercial_safe: true` según el autor) |
| Formato de pesos | GGUF (adaptador `.adapter.gguf` y bundle `.cold` v2); safetensors reportado en metadatos de HF |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 aplicado sobre Qwen3.5-9B. El entrenamiento se hizo en dos etapas: primero un SFT de 2 épocas (160 pasos, `lr=1.6e-4`, sin truncaciones) sobre 320 captions sintéticos de longitud media y alto ritmo, distribuidos en 80 por plataforma y 4 voces de marca; después un DPO con enmascarado de sufijo y conciencia de EOS (`dpo_lr=1.2e-5`, `beta=2.0`, `lambda_nll=0.60`) sobre 160 pares de preferencia estrictamente equilibrados en longitud (50 % elegido más corto, 50 % más largo, `|delta|` medio de 0,94 palabras), con 24 pares de desarrollo y precisión del 100 % en dev.

El autor declara cero datos privados de clientes, cero procedencia de Claude y cero solapamiento entre los 7 splits previos y el conjunto de evaluación final `eval_40_final.jsonl`. La evaluación se realizó en un proceso `llama-server` dedicado con `cache_prompt: false` para evitar la contaminación de la caché de prefijos recurrentes de DeltaNet del modelo base. El adaptador se empaqueta en un bundle `.cold` v2 firmado con Ed25519 y verificado mediante `cold-cartridge verify`.

## Capacidades

- Generación de copy para redes sociales en cuatro plataformas: LinkedIn, X, Instagram y Facebook, con formato nativo por plataforma.
- Cuatro voces de marca predefinidas: `warm_healthcare`, `technical_b2b`, `energetic_coaching` y `founder_direct`.
- Control de estilo orientado a evitar "AI slop": sin em-dashes, sin n-gramas repetidos (0 8-gramas en la evaluación), variabilidad de ritmo medida (`CV 0.576`).
- Generación de captions de longitud media ("mid-band") con ritmo alto, pensadas para ser escaneables.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito; el quickstart desactiva el razonamiento con `--reasoning off`.
- Capacidad multilingüe: no declarada; la prueba de deriva a idiomas no latinos da 0,0 %, pero no se especifica qué idiomas cubre.

## Casos de uso

- **Agencias de marketing con múltiples clientes:** el adaptador permite generar posts en la voz de marca adecuada (sanidad, B2B, coaching o fundador) cargando un único LoRA de 64,5 MB junto al base, reduciendo el coste frente a un modelo por cliente.
- **Generación de calendarios editoriales:** con 8.192 tokens de contexto se pueden pasar briefs de campaña, tono de marca y ejemplos previos en un solo prompt para producir lotes de captions por plataforma.
- **Producción de copy para LinkedIn B2B:** la voz `technical_b2b` y el formato nativo de LinkedIn (evaluado al 90 % en el conjunto final) lo hacen adecuado para posts de thought leadership técnico.
- **Publicaciones para X/Twitter:** la plataforma obtiene el 100 % en la evaluación de 8 puertas, por lo que es la opción más fiable para hilos cortos y posts de engagement.
- **Contenido para Instagram y Facebook:** útiles para equipos de social media que necesitan captions escaneables con ritmo y sin clichés generativos; Instagram logra 90 % y Facebook 100 %.
- **Despliegue local en estaciones de trabajo:** al ser un LoRA GGUF de 64,5 MB sobre un base de 9B cuantizado a Q4_K_M, cabe en GPU de consumo y permite iterar sin enviar briefs a APIs externas.
- **Pipelines de contenido con verificación de integridad:** el bundle firmado y el recibo de evaluación permiten integrar el adaptador en flujos con requisitos de procedencia y auditoría.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (no verificados de forma independiente):

| Evaluacion | Qwen3.5-9B base | gpt-6-luna | claude-sonnet-5-5 | social-captions-v1-9b |
|---|---:|---:|---:|---:|
| `eval_40_final` (8 puertas, todo aprobado) | 7/40 (17,5 %) | n/a | n/a | 38/40 (95,0 %) |
| Desglose por plataforma (FB / IG / LI / X) | 0 / 0 / 0 / 70 % | n/a | n/a | 100 / 90 / 90 / 100 % |
| Enfrentamiento con prompt idéntico (N=20, 8 puertas) | 4/20 (20,0 %) | 4/20 (20,0 %) | 17/20 (85,0 %) | 20/20 (100,0 %) |
| Preferencia ciega a 3 bandas (N=12, primer puesto) | n/a | 1/12 (8,3 %) | 1/12 (8,3 %) | 10/12 (83,3 %), rango medio 1,17 |
| Win rate ciego cara a cara | n/a | 11-1 (91,7 %) | 11-1 (91,7 %) | 0 terceros puestos |
| Cero AI slop / cero em-dashes / ritmo y copy | 95 / 100 / 55 % | 100 / 100 / 100 % | 100 / 100 / 100 % | 100 / 100 / 100 % (CV 0,576, 0 8-gramas) |
| Deriva a idiomas no latinos | 0,0 % (0/40) | 0,0 % (0/20) | 0,0 % (0/20) | 0,0 % (0/40) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las métricas son específicas del dominio de copy para redes sociales.

## Requisitos de hardware

- **VRAM para el adaptador:** 64,5 MB adicionales sobre el modelo base; el peso real está en Qwen3.5-9B.
- **VRAM para el base en Q4_K_M:** aproximadamente 5,5-6,5 GB de pesos, más overhead de contexto KV; con 8.192 tokens de contexto conviene reservar 8-10 GB en total.
- **GPU recomendadas:** RTX 4090 (24 GB) o RTX 3090 para uso local cómodo; A100/H100 para despliegues concurrentes con `llama-server`.
- **GPU de consumo:** cabe en tarjetas de 8 GB con Q4_K_M y contexto moderado; en 12-16 GB hay margen para lotes y contexto completo.
- **Despliegue:** `llama.cpp` / `llama-server --lora`, cargador `cold-serve` o el CLI `cold-cartridge` para verificar el bundle; no se documenta soporte para vLLM ni TGI con este adaptador.
- **Latencia y throughput:** no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `social-captions-v1-9b` (Coldstack) | LoRA 32,2 M sobre Qwen3.5-9B | 8.192 configurado | Copy social en 4 plataformas y 4 voces | Apache-2.0 | GGUF LoRA + bundle `.cold` firmado |
| Qwen3.5-9B base | 9B | no disponible | Modelo generalista | Apache-2.0 (según base) | Hugging Face |
| `gpt-6-luna` | no disponible | no disponible | Modelo propietario generalista | Propietaria | API cerrada |
| `claude-sonnet-5-5` | no disponible | no disponible | Modelo propietario generalista | Propietaria | API cerrada |

La comparación relevante es frente al base sin ajustar: el LoRA eleva el cumplimiento de 8 puertas del 17,5 % al 95,0 % en el conjunto del autor, y frente a Claude Sonnet 5.5 pasa de 85,0 % a 100,0 % en el enfrentamiento con prompt idéntico. Son cifras declaradas por el autor y no replicadas de forma independiente.

## Limitaciones y advertencias

- **Datos de evaluación autopublicados:** todas las métricas provienen del autor; no hay replicación externa ni conjunto de evaluación independiente.
- **Dominio estrecho:** entrenado exclusivamente con 320 captions sintéticos en cuatro voces y cuatro plataformas; fuera de ese espacio (otras redes, otros idiomas, otros tonos) el rendimiento puede degradarse.
- **Riesgo de alucinación:** al ser un ajuste de estilo sobre un modelo generalista, puede introducir afirmaciones no verificadas en el copy; requiere revisión humana antes de publicar.
- **Idiomas no declarados:** no se especifica cobertura multilingüe; la prueba de deriva a idiomas no latinos da 0,0 %, pero no garantiza calidad en castellano u otros idiomas.
- **Contexto limitado a 8.192 tokens en la configuración de referencia:** briefs largos o historiales extensos pueden requerir truncado.
- **Dependencia del ecosistema Coldstack:** el bundle `.cold` y la verificación Ed25519 requieren el CLI `cold-cartridge`; el uso con `llama.cpp` estándar solo cubre el adaptador GGUF.
- **Licencia Apache-2.0:** permite uso comercial, pero el autor la declara `commercial_safe: true` sin que se detallen restricciones adicionales; conviene revisar el archivo NOTICE del bundle.
- **Cero descargas y cero likes en el momento de la consulta:** no hay evidencia de uso en producción ni validación por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Coldstack/social-captions-v1-9b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio de cartuchos y benchmarks: https://github.com/coldstack-dev/cold-cartridges
- Benchmark de evaluación: https://github.com/coldstack-dev/cold-cartridges/blob/main/benchmarks/social-captions-eval/README.md
- Bundle firmado v1.3.7: https://github.com/coldstack-dev/cold-cartridges/releases/download/v1.3.7/social-captions-v1-9b.cold.tar.gz
- Adaptador GGUF: https://github.com/coldstack-dev/cold-cartridges/releases/download/v1.3.7/social-captions-v1-9b.adapter.gguf
- Clave pública de firma: https://github.com/coldstack-dev/cold-cartridges/releases/download/v1.3.7/coldstack-blitz.pub
- Cargador Coldstack: https://github.com/ColdStack-dev/coldstack
