# companyjupiter/Gemma4-E4B-3bit-Android-CPU

## Resumen

Gemma 4 E4B 3-bit Android CPU es un paquete de inferencia en dispositivo (on-device) derivado de Gemma 4 E4B de Google, cuantizado a 3 bits y empaquetado por companyjupiter para su ejecución exclusiva sobre CPU ARM64 en Android 8.0 o superior (API 26+). El objetivo es ofrecer inferencia local sin dependencias de NPU de fabricante, de modo que funcione en telefonos con Snapdragon, Exynos, Dimensity y Tensor.

El repositorio de Hugging Face (5,4 GB) distribuye los pesos junto con un APK de unos 369 KB que descarga los pesos en el primer arranque y despues opera completamente sin conexion. El autor publica mediciones de velocidad de decodificacion en tres niveles de ISA ARM64 (i8mm, dotprod y NEON base), con resultados de hasta 50,43 tokens/s en un Galaxy S26.

La relevancia de esta ficha radica en que documenta una de las pocas distribuciones públicas de un modelo Gemma 4 cuantizado a 3 bits orientado a moviles, aunque con informacion tecnica muy limitada sobre el modelo base y sin datos de benchmarks de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4 E4B; arquitectura concreta no documentada en la model card) |
| Parametros totales | no disponible (la nomenclatura "E4B" sugiere aproximadamente 4B, dato no confirmado en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits (unica variante distribuida en este repositorio) |
| Idiomas soportados | no disponible |
| Licencia | Gemma Terms of Use (etiqueta `license: other`, `license_name: gemma`) |
| Formato de pesos | no disponible de forma explicita; el APK descarga los pesos del repositorio y los ejecuta con binarios PIE propios sobre ARM64 |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo base Gemma 4 E4B, ni el numero de tokens de entrenamiento, ni la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla el metodo de cuantizacion a 3 bits empleado (por ejemplo, GPTQ, AWQ o cuantizacion entera propia).

Lo que si se describe es la capa de despliegue: el APK incluye tres binarios PIE endurecidos compilados para API 26, enlazados unicamente contra `libc.so` y `libdl.so`, y selecciona automaticamente el nivel de ISA mas rapido soportado por `/proc/cpuinfo`. Los tres niveles son i8mm (ARMv8.6+, dispositivos de 2022 en adelante), dotprod (ARMv8.2+, 2019-2021) y NEON base (ARMv8.0, 2016-2018), con el objetivo declarado de evitar `SIGILL` en dispositivos antiguos. La descarga inicial de pesos admite reanudacion mediante HTTP Range.

## Capacidades

- Generacion de texto en local sobre CPU ARM64, sin conexion tras la descarga inicial de los pesos.
- Ejecucion en Android 8.0+ (API 26+) con arquitectura arm64-v8a.
- Seleccion automatica de ISA ARM64 (i8mm, dotprod, NEON base) para maximizar el rendimiento segun el dispositivo.
- Descarga reanudable de pesos con HTTP Range en el primer arranque.
- Verificacion criptografica de artefactos: sumas SHA-256 y firma detached OpenSSH Ed25519.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio, modo de razonamiento ni multilinguesimo especifico.

## Casos de uso

- Asistentes de texto sin conexion en moviles: el modelo se ejecuta integramente en la CPU del telefono, por lo que resulta adecuado para aplicaciones que deben funcionar en modo avion, zonas sin cobertura o entornos con requisitos de privacidad donde los datos no pueden salir del dispositivo.
- Aplicaciones de privacidad y cumplimiento normativo: al no requerir llamadas a la nube, permite procesar texto sensible (notas personales, mensajes, documentos) sin transmitirlo a terceros, lo que simplifica el cumplimiento del RGPD en escenarios de consumo.
- Despliegue en parque heterogeneo de dispositivos: la seleccion automatica de ISA entre i8mm, dotprod y NEON base permite distribuir una unica APK a dispositivos de 2016 a 2026 sin recompilar por familia de SoC ni depender de NPU de fabricante.
- Prototipado y evaluacion de modelos Gemma 4 en movilidad: util para desarrolladores que quieren medir el comportamiento de un Gemma 4 cuantizado a 3 bits en hardware real de telefono antes de comprometerse con una integracion mayor.
- Aplicaciones de campo o entornos aislados: el funcionamiento 100% offline tras la descarga encaja en escenarios de inspeccion, logistica o educacion en zonas con conectividad intermitente.
- Base para integraciones Android nativas: el APK y los binarios PIE incluidos sirven como referencia para equipos que quieran empaquetar su propia aplicacion Android con inferencia local sobre ARM64.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor solo publica mediciones de velocidad de decodificacion:

| Nivel ISA | Binario | Dispositivos objetivo | Decodificacion medida |
|---|---|---|---|
| Tier 1 (i8mm) | `tj_e4b_public` | ARMv8.6+ (SD 8 Gen 1+, Exynos 2200+, Dimensity 9000+, Tensor G2+) | 50,43 tok/s (32 tokens) / 47,48 tok/s (80 tokens) en Galaxy S26 |
| Tier 2 (dotprod) | `tj_e4b_public_dotprod` | ARMv8.2+ (SD 855/865/888, Exynos 990/2100) | 39,43 tok/s (coincidencia exacta de tokens) |
| Tier 3 (NEON base) | `tj_e4b_public_base` | ARMv8.0 64 bits (2016-2018) | 13,58 tok/s (coincidencia exacta de tokens) |

## Requisitos de hardware

- Almacenamiento: aproximadamente 5,5 GB libres recomendados en el dispositivo, segun la model card.
- Memoria: 4 GB de RAM o mas recomendados.
- Sistema operativo: Android 8.0+ (API 26+), arquitectura arm64-v8a.
- GPU: no se requiere GPU; la inferencia es exclusivamente sobre CPU ARM64.
- Aceleradores: sin dependencias de NPU de fabricante (Snapdragon, Exynos, Dimensity y Tensor soportados por igual).
- Despliegue: APK propio `TJ_E4B_Public.apk` (~369 KB) que descarga los pesos del repositorio. No se documenta soporte para vLLM, llama.cpp, Ollama, TGI ni otros runners.
- Latencia y throughput: entre 13,58 y 50,43 tokens/s de decodificacion segun el nivel de ISA y el dispositivo, con los valores citados arriba.

## Comparativa con modelos similares

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa rigurosa con alternativas de la misma categoria (modelos cuantizados para inferencia en CPU de movil). Faltan parametros del modelo base, contexto, benchmarks de calidad y datos de las alternativas.

| Aspecto | Gemma 4 E4B 3-bit Android CPU | Alternativas |
|---|---|---|
| Parametros | no disponible | no disponible |
| Contexto | no disponible | no disponible |
| Rendimiento de calidad | no disponible | no disponible |
| Licencia | Gemma Terms of Use | no disponible |
| Disponibilidad | Repositorio Hugging Face + APK | no disponible |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, tasa de alucinacion ni comportamiento en idiomas distintos del que se asuma por defecto; no hay informacion sobre idiomas soportados.
- No hay datos de evaluacion de calidad del modelo cuantizado a 3 bits; la cuantizacion agresiva suele degradar el rendimiento frente a versiones de mayor precision, pero no se aportan mediciones que lo cuantifiquen.
- La licencia es la Gemma Terms of Use, con restricciones de uso comercial y de redistribucion que deben revisarse antes de integrar el modelo en un producto; el repositorio usa `license: other` con `license_name: gemma`.
- El paquete esta atado a Android ARM64 y a los binarios incluidos en el APK; no se documenta portabilidad a otros sistemas ni a otros formatos de pesos.
- Los artefactos se firman con una clave OpenSSH Ed25519 cuyo firmante es `release@teamjupiter.local`; conviene verificar la huella `SHA256:AR1g0K+a0PzGmyd8MdATtMBm7PEkP/1gJMXsrsR9j+g` antes de instalar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria del paquete.
- El primer arranque requiere conexion a red para descargar aproximadamente 5,4 GB de pesos; el funcionamiento offline solo aplica despues de esa descarga.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/companyjupiter/Gemma4-E4B-3bit-Android-CPU
- APK de instalacion: https://huggingface.co/companyjupiter/Gemma4-E4B-3bit-Android-CPU/resolve/main/release_bin/TJ_E4B_Public.apk
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- No se han encontrado en la informacion disponible otros enlaces a papers, blogs, repositorios o demos.
