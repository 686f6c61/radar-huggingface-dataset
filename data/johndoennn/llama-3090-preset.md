# JohnDOeNNN/llama-3090-preset

## Resumen
`JohnDOeNNN/llama-3090-preset` no es un modelo de lenguaje, sino un paquete precompilado de `llama.cpp` y scripts de despliegue optimizados para ejecutar el modelo Qwen4-35B-A3B en una GPU NVIDIA RTX 3090 de 24 GB. Lo publica el usuario JohnDOeNNN el 26 de diciembre de 2026 y el repositorio ocupa unos 0,1 GB, ya que los pesos del modelo no se alojan en él: un script `download.sh` los descarga bajo demanda (cuantización UD-IQ4_XS de 32 GB desde unsloth) y verifica su hash.

El paquete aplica un parche de sudoingX (commit 8326b56, originalmente escrito para una RTX 3060) con correcciones locales para arquitectura sm_86 y CUDA 13.5, orientado a acelerar la inferencia mediante decodificación especulativa MTP (multitoken prediction) con longitud de borrador 2. Requiere un contenedor Arch Linux y driver 580 o superior.

Su relevancia es práctica: ofrece una receta reproducible y con mediciones de rendimiento para servir un modelo MoE de 35B parámetros en una GPU de consumo. Las pruebas (32K de contexto, 370 W, Ryzen 5950X, mediana de 3 ejecuciones) reportan entre 138 y 221 tok/s según el prompt y si se activan los "switches" optimizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica al repositorio (paquete de despliegue llama.cpp); el modelo objetivo Qwen4-35B-A3B es MoE segun la model card |
| Parametros totales | No disponible en el repositorio (modelo objetivo: 35B-A3B) |
| Parametros activos | No disponible (modelo objetivo: A3B, ~3B activos segun nomenclatura) |
| Longitud de contexto | Probado a 32K y 128K (128K deja 2,2 GB libres en 24 GB) |
| Tipos de cuantizacion | UD-IQ4_XS (32 GB) descargada por `download.sh`; el parche incluye tipos de bajo bit en los kernels rápidos de expertos |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (via llama.cpp), descargado aparte |

## Arquitectura y entrenamiento
El repositorio contiene un build parcheado de `llama.cpp` para CUDA 13.5 y sm_86. Incluye `patched.txz` (servidor, scripts de lanzamiento y benchmark, `boot.sh`), `parent.txz` (build sin parchear, commit b580dc1, para comparativas), `source.patch`/`source.tgz` (cambios locales sobre 8326b56 y la carpeta `rtx3090`) y `bridge.py` (cliente de un enlace cifrado). Los cambios locales consisten en tipos de bajo bit en los kernels rápidos de expertos, dos correcciones para el kernel de cuatro filas, una corrección del planificador y scripts de lanzamiento y medición. La aceleración base proviene del parche de sudoingX orientado a MTP, que implementa decodificación especulativa con longitud de borrador 2.

No se documenta en la información disponible el entrenamiento del modelo Qwen4-35B-A3B, ni el número de tokens, dataset o técnicas de alineación. El modelo no es responsabilidad de este repositorio: se descarga desde unsloth en cuantización UD-IQ4_XS.

## Capacidades
- Servir un LLM en local mediante servidor HTTP de `llama.cpp` (por defecto en 127.0.0.1:8080).
- Decodificación especulativa MTP con longitud de borrador 2, con mejora medida sobre el build sin parchear.
- Gestión de contextos largos: probado a 32K y 128K tokens en 24 GB de VRAM.
- Scripts de benchmark integrados para medir tok/s en prompts de chat, código y contexto largo.
- Modo relay opcional: `boot.sh` con `relay.py` y `bridge.py` sirve a través de un relay SSH con TLS y certificado de cliente.
- Compatibilidad específica con RTX 3090 (sm_86) en contenedor Arch Linux con driver 580+.
- Capacidades del modelo subyacente (razonamiento, código, tool calling, multilingüismo): no disponibles en la información proporcionada.

## Casos de uso
- Inferencia local en estación de trabajo con una RTX 3090: usar `serve.sh` tras `setup.sh` y `download.sh` para exponer un endpoint compatible con OpenAI en localhost, sin depender de la nube.
- Benchmarking de MTP: comparar `parent.txz` (sin parche) frente a `patched.txz` sobre los mismos prompts para cuantificar la ganancia de la decodificación especulativa en tu hardware.
- Servido de contexto largo: lanzar con `CTX=131072` para procesar documentos extensos o repositorios completos con 2,2 GB de margen de VRAM.
- Despliegue remoto seguro: emplear el relay SSH con TLS y certificado de cliente (`/dev/shm/k/client.crt`) para acceder al servidor desde fuera de la máquina.
- Investigación reproducible en IA: reconstruir el build aplicando `source.patch` sobre el commit 8326b56 en lugar de ejecutar binarios ajenos.
- Evaluación de cuantización baja: probar la UD-IQ4_XS (32 GB) y los tipos de bajo bit de los kernels de expertos para estudiar el impacto de la cuantización en rendimiento y calidad.

## Benchmarks y rendimiento
Mediciones reportadas en la model card (2026-12-27, tarjeta alquilada a 370 W, Ryzen 5950X, contexto 32K, borrador MTP longitud 2, mediana de 3 ejecuciones, tok/s):

| Prompt | Switches off | Switches on |
|---|---|---|
| chat | 138,0 | 177,5 |
| code | 182,5 | 221,0 |
| 8K | 157,8 | 210,5 |
| 32K | 157,2 | 194,3 |

Nota: el texto a temperatura 0 difiere entre las dos configuraciones; no se comparó la calidad de salida. No hay benches estándar (MMLU, HumanEval, GSM8K).

## Requisitos de hardware
- GPU: NVIDIA RTX 3090 de 24 GB (sm_86); el parche original de sudoingX se escribió para RTX 3060.
- VRAM: el modelo en UD-IQ4_XS ocupa 32 GB en disco y se descarga a VRAM; a 32K de contexto cabe en 24 GB, a 128K deja 2,2 GB libres.
- RAM: unos 30 GB durante la descarga de 32 GB.
- Sistema: contenedor Arch Linux, root, driver 580 o superior, CUDA 13.5; librerías CUDA desde PyPI.
- Despliegue: servidor propio de `llama.cpp` incluido en `patched.txz` (endpoint HTTP) y relay SSH con TLS opcional.
- Rendimiento: entre 138 y 221 tok/s según prompt y configuración (ver tabla).
- Consumo: 370 W informados en la prueba.

## Comparativa con modelos similares
No disponible: la información no incluye alternativas comparables. La comparación interna si se documenta: `parent.txz` (commit b580dc1, sin parche) frente a `patched.txz` sobre los mismos prompts, con ganancias de 35% (chat: 138,0 → 177,5), 21% (code: 182,5 → 221,0), 33% (8K: 157,8 → 210,5) y 24% (32K: 157,2 → 194,3).

## Limitaciones y advertencias
- No es un modelo: no contiene pesos; sin ejecutar `download.sh` (32 GB) no sirve para inferencia.
- Requisitos estrictos: Arch Linux, root, driver 580+, CUDA 13.5 y sm_86; no está garantizado en otras distribuciones o arquitecturas.
- Ejecuta binarios de terceros: el propio autor recomienda precaución o compilar desde el parche.
- El texto a temperatura 0 difiere entre configuraciones; la calidad no se evaluó frente al build sin parche.
- Licencia MIT del paquete, pero las licencias y condiciones del modelo Qwen4-35B-A3B descargado no se detallan aquí.
- Idiomas y capacidades del modelo subyacente no verificados en el repositorio.
- Repositorio muy reciente (0 descargas, 0 likes) y sin mantenimiento demostrado.
- El modo relay espera un certificado en `/dev/shm/k/client.crt`; si falta, el arranque falla.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/JohnDOeNNN/llama-3090-preset
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Parche original sudoingX: https://github.com/sudoingX/qwen4-35b-mtp
