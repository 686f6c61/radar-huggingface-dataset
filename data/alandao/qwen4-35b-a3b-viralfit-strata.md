# alandao/qwen4-35b-a3b-viralfit-strata

## Resumen

`alandao/qwen4-35b-a3b-viralfit-strata` es un repositorio de ficheros preparados para el motor de inferencia Strata a partir del fine-tune ViralFit del modelo Qwen4-35B-A3B, publicado por el usuario alandao. No se trata de un modelo entrenado desde cero, sino de un empaquetado derivado de un GGUF Q4_K_M fusionado que reorganiza los pesos en una vista de tronco de 40 bloques, un paquete denso con 901 tensores y un perfil de expertos de 40 x 256 entradas.

El modelo base Qwen4-35B-A3B responde a una arquitectura MoE (Mixture of Experts) con 35.037.607.040 parámetros totales según los metadatos del Hub. El sufijo A3B sugiere aproximadamente 3.000 millones de parámetros activos por token, aunque este dato no está confirmado en la información disponible. La relevancia de este repositorio es logística: permite lanzar el motor Strata con argumentos predefinidos sobre un fine-tune que la herramienta de auto-configuración no reconoce todavía.

El repositorio ocupa 22,3 GB y contiene únicamente artefactos de preparación (GGUF, binarios de índice y perfiles de expertos), sin pesos en formato safetensors ni documentación sobre el entrenamiento del fine-tune ViralFit.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), inferida del sufijo A3B; detalles no disponibles |
| Parámetros totales | 35.037.607.040 |
| Parámetros activos | No disponible (el sufijo A3B sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | 32.768 tokens (configuración de ejemplo del motor Strata) |
| Tipos de cuantización | Q4_K_M (fichero base fusionado); el repositorio incluye vista de tronco y paquete denso derivados |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (`trunk40.gguf`), paquete denso (`dense.bin`, `index.txt`), perfil de expertos (`expert-profile.bin`) |

## Arquitectura y entrenamiento

La arquitectura del modelo base es MoE, según se desprende del identificador Qwen4-35B-A3B y de la presencia de un perfil de expertos de 40 x 256 entradas en el repositorio. El fine-tune ViralFit fue fusionado en un GGUF Q4_K_M y posteriormente procesado con herramientas propias de Strata (`qwen4_split_gguf.py`, `iq_pack.py`, `make_profile.py`) para generar una vista de tronco de 40 bloques (`trunk40.gguf`, 21,4 GB), un paquete denso con 901 tensores e índice de conversiones, y un ranking uniforme de expertos.

El repositorio conserva la tabla PLE de n-gramas dentro del fichero fusionado original, que se referencia externamente mediante el argumento `--ple-gguf`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO en el fine-tune ViralFit.

## Capacidades

- Generación de texto conversacional, según la etiqueta `conversational` del Hub.
- Compatibilidad con endpoints (`endpoints_compatible`).
- Decodificación especulativa configurable mediante el argumento `--spec 2` del motor Strata.
- Gestión de contexto de hasta 32.768 tokens con caché KV en fp16.
- Prefill configurable hasta 4096 tokens.
- No se dispone de información sobre tool calling, capacidades de agente, multilingüismo, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Despliegue en el motor Strata con configuración manual: el repositorio incluye los argumentos exactos (`--pack`, `--native`, `--ple-gguf`, `--expert-profile`) para lanzar el fine-tune sin pasar por la auto-configuración de Strata, que rechaza builds personalizados de Qwen4.
- Evaluación de fine-tunes comunitarios: permite probar el fine-tune ViralFit en un entorno controlado con perfil de expertos uniforme antes de integrarlo en producción.
- Investigación sobre enrutamiento de expertos: el fichero `expert-profile.bin` con ranking uniforme de 40 x 256 expertos sirve como línea base para estudiar políticas de selección de expertos.
- Experimentación con decodificación especulativa: el argumento `--spec 2` permite medir el impacto en latencia sobre un MoE de 35B con cuantización Q4_K_M.
- Benchmarking de motores de inferencia: la vista de tronco de 40 bloques y el paquete denso de 901 tensores facilitan comparar el rendimiento de Strata frente a llama.cpp o vLLM sobre el mismo fine-tune.
- Prototipado conversacional con contexto largo: los 32.768 tokens de ventana permiten mantener conversaciones multi-turno extensas en entornos de prueba con reserva de VRAM de 512 MiB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el fichero `trunk40.gguf` ocupa 21,4 GB, por lo que se requiere al menos ~22 GB de VRAM para cargarlo completo en Q4_K_M; el repositorio completo son 22,3 GB.
- GPU recomendadas: A100 40GB, H100 80GB o RTX 4090 24GB (esta última al límite, con `--vram-reserve-mib 512`).
- Cabe en consumer GPU de 24 GB únicamente con la vista de tronco; el fichero fusionado completo puede requerir más memoria.
- Opciones de despliegue: motor Strata (configuración manual con los argumentos del repositorio); no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI para estos artefactos preparados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| alandao/qwen4-35b-a3b-viralfit-strata | 35,04B (MoE) | 32.768 | No disponible | GGUF + artefactos Strata |
| Qwen4-35B-A3B oficial (UD-Q4_K_XL) | ~35B (MoE) | No disponible | No disponible | GGUF vía Strata auto-setup |
| alandao/qwen4-35b-a3b-viralfit | ~35B (MoE) | No disponible | No disponible | GGUF Q4_K_M fusionado |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de rendimiento ni de licencia para contrastar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- La herramienta `strata launch --model-path` y `strata models import` rechazan este fine-tune con el error "this is not a model size Strata knows"; es obligatorio lanzar el motor con los argumentos manuales documentados.
- El repositorio no contiene pesos en safetensors ni información sobre el proceso de entrenamiento del fine-tune ViralFit.
- Licencia no disponible: no se puede confirmar el uso comercial permitido.
- Idiomas soportados no disponibles.
- El perfil de expertos es uniforme (40 x 256), lo que puede no reflejar la distribución real de activación de expertos del modelo.
- La tabla PLE de n-gramas debe referenciarse externamente con `--ple-gguf` apuntando al GGUF Q4_K_M fusionado; sin ese fichero el motor no puede cargar el modelo completo.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.
- El repositorio tiene 0 descargas y 0 likes, sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/alandao/qwen4-35b-a3b-viralfit-strata
- Fine-tune base referenciado: alandao/qwen4-35b-a3b-viralfit (ruta mencionada en la model card, sin URL completa)
- Documentación del motor Strata: `docs/QWEN4_35B.md` §3 (referencia interna, sin URL pública disponible)
