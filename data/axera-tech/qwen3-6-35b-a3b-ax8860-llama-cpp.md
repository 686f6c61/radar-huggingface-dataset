# AXERA-TECH/Qwen3.6-35B-A3B-AX8860-llama.cpp

## Resumen
Qwen3.6-35B-A3B-AX8860-llama.cpp es una distribucion cuantizada y empaquetada por AXERA-TECH del modelo multimodal Qwen3.6-35B-A3B de Alibaba Qwen, preparada para ejecutarse en los SoC NPU AX8860 y AX8860P mediante `llama.cpp` con el backend `ggml-axera`. El modelo base es un Mixture-of-Experts de 256 expertos con 3B parametros activos, admite texto e imagen como entrada, ofrece hasta 256K tokens de contexto y cache KV en FP8.

La relevancia de esta publicacion es que traslada un modelo MoE multimodal de gran escala a hardware de borde (edge) con memoria unificada de 32-64 GB, incorporando decodificacion especulativa DFlash2 sobre NPU, concurrencia de hasta 16 slots, cache de prefijos por LCP entre slots y un servidor compatible con la API de OpenAI. El repositorio ocupa 25,3 GB y acumula unas 18.000 descargas.

El pipeline declarado es `image-text-to-text` y los idiomas etiquetados son chino e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) de 256 expertos, transformer, con codificador visual; backend `ggml-axera` sobre `llama.cpp` |
| Parametros totales | 35B (familia Qwen3.6-35B-A3B; recuento sin verificar por el autor) |
| Parametros activos | 3B (denominacion A3B) |
| Longitud de contexto | Hasta 256K tokens (262.144); presets de 32K, 128K y 256K |
| Tipos de cuantizacion | GGUF con precision NVFP4; cache KV en FP8; cache KV unificada en modo `-kvu` para multiusuario |
| Idiomas soportados | Chino e ingles (etiquetas `zh`, `en` de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 25,3 GB), distribuido con scripts `run.sh`, `bench.sh` y `model.json` para `ax-model-manager` |

## Arquitectura y entrenamiento
El modelo es una variante MoE de Qwen3.6 con 256 expertos y 3B parametros activos por token, disenada para entradas multimodales (texto e imagen) mediante un codificador visual ViT configurable (por defecto alta precision; opcion `VIT=640x480` con codificacion de imagen de aproximadamente 116 ms). Sobre el modelo base, AXERA-TECH aplica cuantizacion NVFP4 a los pesos y FP8 al cache KV, y anade un modelo borrador para decodificacion especulativa lossless denominada DFlash2, ejecutada en la NPU.

La pila de inferencia es `llama.cpp` con el backend propietario `ggml-axera`. Incorpora cache de prefijos multi-turno por prefijo comun mas largo (LCP) en todos los slots, cache de prompts en RAM entre slots y opcionalmente persistencia en SSD (`CACHE_DIR`, 32 GiB por defecto). El modo de razonamiento se controla con `--reasoning off|auto`; cuando esta activado se emplean las etiquetas think del modelo base. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens vistos ni si hubo etapas de RLHF o DPO en la model card de esta cuantizacion.

## Capacidades
- Generacion de texto y conversacion multi-turno en chino e ingles.
- Comprension de imagenes (pipeline `image-text-to-text`), con resolucion de codificacion ajustable.
- Razonamiento extenso en modo `auto` mediante etiquetas think (desactivado por defecto en los presets).
- Generacion de codigo, CSS/SVG y reescritura de codigo.
- Razonamiento matematico y derivaciones simbolicas paso a paso.
- Salida estructurada: JSON y tablas, con altas tasas de aceptacion en decodificacion especulativa.
- Servidor compatible con OpenAI (`/v1/chat/completions`) para integracion con clientes y agentes.
- Concurrencia multiusuario con 1, 4, 8 y 16 slots y cache KV unificada.
- Cache de prefijos y prompts: reutilizacion medida de entre el 92,9% y el 94,7% en cargas de agentes multi-turno.
- Decodificacion especulativa DFlash2 activable o desactivable (`DFLASH=0`).
- Extraccion de caracteristicas (`feature-extraction`) segun las etiquetas del repositorio.
- No se documenta soporte explicito de tool calling ni function calling en la model card; tampoco soporte de audio.

## Casos de uso
- Agente de programacion en local: con el preset `agent-128k` (contexto de 128K, DFlash2 y 4 GiB de cache RAM) el modelo mantiene el estado de un repositorio o una sesion MCP, con velocidades de 153,7 t/s en codigo convencional y hasta 218,8 t/s en tareas de SVG.
- Servicio de atencion multiusuario embebido: los presets `multi-4`, `multi-8` y `multi-16` reparten un pool KV de 256K entre slots (64K, 32K y 16K por usuario), con picos de 321,2, 376,4 y 466,5 t/s respectivamente, adecuado para desplegar en un servidor con 64 GB de memoria y 48 GiB de CMM.
- Analisis de documentos largos: el preset `single-256k` procesa entradas de hasta 256K tokens con prefill de 1.995 t/s a 118K y decode estable de 73,8-74,0 t/s entre 4K y 256K, con recuperacion precisa en pruebas de 122K tipo needle-in-a-haystack.
- Procesamiento de imagenes en el borde: vigilancia, inspeccion industrial o lectura de formularios con `-i imagen.jpg`, usando `VIT=640x480` para reducir el coste de codificacion a unos 116 ms por imagen.
- Generacion estructurada de datos: extraccion a JSON y tablas con 249,3 t/s y 98,5% de aceptacion especulativa, util para pipelines ETL o normalizacion de registros.
- Asistencia matematica y tecnica: derivaciones paso a paso con 223,0 t/s y 83,3% de aceptacion, apropiada para herramientas educativas o de calculo simbolico asistido.
- Backend local para clientes compatibles con OpenAI: mediante `sh run.sh -s 8080` se expone `/v1/chat/completions` para integrar el modelo en aplicaciones existentes sin cambios de API.
- Despliegue gestionado en flotas de dispositivos AX8860: el `model.json` integrado permite a `ax-model-manager` (>= v0.8.5) importar y seleccionar entre 8 presets predefinidos.

## Benchmarks y rendimiento
Mediciones publicadas por el autor en AX8860 / AX8860P con `--jinja --reasoning off` y `temp=0.0` salvo indicacion. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Escenario | Metrica | Valor |
|---|---|---|
| Single-user, DFlash2, secuencia continua | Decode | 266,2 t/s (aceptacion 100,0%) |
| Single-user, DFlash2, edicion de codigo | Decode | 255,2 t/s (aceptacion 98,0%) |
| Single-user, DFlash2, JSON/tablas | Decode | 249,3 t/s (aceptacion 98,5%) |
| Single-user, DFlash2, derivacion matematica | Decode | 223,0 t/s (aceptacion 83,3%) |
| Single-user, DFlash2, SVG | Decode | 218,8 t/s (aceptacion 70,4%) |
| Single-user, sin especulacion | Prefill | 5.280 t/s (4K) / 3.750 t/s (18K) / 1.995 t/s (118K) |
| Single-user, sin especulacion | Decode | 73,8-74,0 t/s (4K a 256K) |
| 4 slots (`-np 4`) | Matematicas / pico mixto | 398,5 t/s / 321,2 t/s; 26,0 GiB CMM |
| 8 slots (`-np 8`) | Matematicas / pico mixto | 529,9 t/s / 376,4 t/s; 26,1 GiB CMM |
| 16 slots (`-np 16`) | Matematicas / pico mixto | 588,8 t/s / 466,5 t/s; ~27,0 GiB CMM |
| 16 slots con 1 VLM + 15 texto | Agregado | 243,3 t/s; 27,0 GiB CMM |
| Cache de prefijos multi-turno | Reutilizacion | 92,9% single (cambio a 118K en 640 ms); 94,7% con 4 slots; 228,3 t/s de pico con 16 agentes reales |

## Requisitos de hardware
- Plataforma obligatoria: SoC AXERA AX8860 o AX8860P con SDK V0.9.0+ recomendado (minimo V0.5.1+); no esta pensado para GPU convencionales.
- Memoria: 32 GB totales en configuracion 6 GiB OS + 26 GiB CMM (pico de 23,6-24,9 GiB CMM en NP=1 32K/128K y NP=4/8 128K); 64 GB o mas en 16 GiB OS + 48 GiB CMM para NP=1..16 con 256K (pico aproximado de 27,0 GiB CMM).
- Almacenamiento: se recomienda NVMe SSD, con la opcion de cache de prompts en disco (32 GiB por defecto).
- Tiempo de arranque en frio: aproximadamente 35 segundos, incluyendo modelo principal, codificador visual y modelo borrador DFlash2.
- Despliegue: `llama.cpp` con backend `ggml-axera` (scripts `run.sh` y `bench.sh`), servidor compatible con OpenAI, y `ax-model-manager` >= v0.8.5 con `model.json`. No se mencionan vLLM, Ollama ni TGI en esta distribucion.
- Latencia de tareas concretas: codificacion de imagen 640x480 en aproximadamente 116 ms; reanudacion de contexto de 118K desde cache en 640 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Observaciones |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-AX8860-llama.cpp | 35B totales, 3B activos | 256K | NPU AX8860/AX8860P | Apache 2.0 | Cuantizado en NVFP4, DFlash2 y hasta 16 slots |
| Qwen/Qwen3.6-35B-A3B | 35B totales, 3B activos | No disponible en esta informacion | GPU / servidor generico | Apache 2.0 | Modelo base en precision original; sin optimizaciones especulativas para AX8860 |
| Otras variantes GGUF de Qwen3.6-35B-A3B | 35B totales, 3B activos | No disponible | CPU/GPU con llama.cpp estándar | Apache 2.0 | No se dispone de datos de rendimiento en la informacion proporcionada |

No se dispone de comparativas con modelos de la misma categoria que operen exclusivamente sobre NPU de borde.

## Limitaciones y advertencias
- Exclusividad de hardware: el repositorio solo es ejecutable en AX8860/AX8860P con `ggml-axera`; no es portable a GPU sin usar otra cuantizacion del modelo base.
- Tamanos de parametros sin verificar: el recuento de parametros esta marcado como no verificado por el autor; no deben inferirse tamanos de pesos ni VRAM a partir de la etiqueta del nombre.
- Restricciones de memoria: con 32 GB de RAM total es obligatorio ajustar `CACHE_RAM` y `CTXCP` y especificar `CTX=131072` para evitar agotamientos de memoria del sistema; `NP=16` con 128K exige la configuracion 5 GiB OS + 27 GiB CMM.
- Idiomas: solo se declaran chino e ingles; el rendimiento en castellano no esta documentado.
- Razonamiento desactivado por defecto: los presets usan `--reasoning off`; activar el modo `auto` requiere el preset `single-128k-think` o `REASONING=auto`.
- Riesgo de alucinacion: no se han publicado tasas de error ni evaluaciones de factibilidad; como en cualquier modelo generativo, las salidas deben verificarse en produccion.
- Sesgos: no se documentan analisis de sesgos en la model card.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion; el software `llama.cpp` y los binarios de AXERA pueden estar sujetos a sus propias condiciones, no detalladas en la model card.
- Los binarios descargados de Hugging Face no incluyen permisos de ejecucion: se invocan con `sh`.
- La cuantizacion NVFP4 y la decodificacion especulativa se describen como lossless, pero no se aportan informes externos de validacion de precision.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/AXERA-TECH/Qwen3.6-35B-A3B-AX8860-llama.cpp
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- README en ingles (referenciado en la model card): README_EN.md dentro del repositorio
- `ax-config`: https://github.com/AXERA-TECH/ax-config
- `ax-model-manager`: https://github.com/AXERA-TECH/ax-model-manager
