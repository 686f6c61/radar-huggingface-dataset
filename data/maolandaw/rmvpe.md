# maolandaw/RMVPE

## Resumen

RMVPE es un modelo de estimación de frecuencia fundamental (F0) para voz, desarrollado originalmente en el proyecto Dream-High/RMVPE y distribuido como checkpoint dentro del repositorio `lj1995/VoiceConversionWebUI` (el ecosistema de RVC, Retrieval-based Voice Conversion). Esta ficha concreta, publicada por `maolandaw`, no es un modelo nuevo ni un reentrenamiento: es una conversión del checkpoint original de PyTorch a formato BurnPack (`.bpk`) para su uso con el runtime en Rust/Burn `maolan-vocal`.

El modelo estima el pitch a partir de audio mono a 16 kHz y se emplea como componente auxiliar en generadores RVC condicionados por F0. No es un generador de conversión de voz por sí mismo: su función es producir la trayectoria de F0 que alimenta al generador. El encoder de voz complementario en este ecosistema es `maolan/HuBERT-burn`.

La relevancia de esta conversión es de infraestructura: permite ejecutar la estimación de pitch en un stack Rust nativo sin dependencia de PyTorch, con pesos en F32 y una utilidad de conversión reproducible que verifica el checkpoint de origen por tamaño y SHA-256. El artefacto ocupa 362.014.720 bytes (aproximadamente 0,34 GiB) y contiene 741 tensores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para estimacion de F0 (RMVPE); arquitectura interna no detallada en la informacion disponible |
| Parametros totales | no disponible (741 tensores en F32; el manifiesto no declara recuento de parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio; ventana FFT de 1024 muestras, hop de 160 muestras) |
| Tipos de cuantizacion | pesos almacenados en F32; la conversion expande los pesos F16 originales a F32 sin reentrenar |
| Idiomas soportados | no disponible (procesa senal de voz independientemente del idioma; no se declara lista de idiomas) |
| Licencia | MIT (con aviso adicional de uso de investigacion y responsabilidad del usuario en el LICENSE del repositorio de origen) |
| Formato de pesos | BurnPack (`.bpk`) mas manifiesto JSON (`rmvpe.json`) y `SHA256SUMS` |

Parametros de procesamiento de senal declarados en el manifiesto:

| Parametro | Valor |
|---|---|
| Canales mel | 128 |
| Clases de pitch | 360 |
| FFT / ventana | 1024 muestras |
| Hop | 160 muestras |
| Umbral de voicing por defecto | 0,03 |
| Frecuencia de muestreo de entrada | 16 kHz mono |
| Tamano del archivo de pesos | 362.014.720 bytes |
| Tensores | 741 (F32) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna de RMVPE mas alla de su funcion: estimacion de F0 sobre representaciones mel de 128 canales, con 360 clases de pitch y un umbral de voicing configurable (0,03 por defecto). El pipeline de procesamiento emplea ventanas de 1024 muestras con hop de 160, lo que a 16 kHz equivale a marcos de 64 ms con salto de 10 ms.

No se detallan en la informacion proporcionada los datos de entrenamiento, el numero de tokens o horas de audio, ni si hubo etapas de ajuste fino con RLHF/DPO (no aplicables en un estimador de pitch). Tampoco se documenta ninguna innovacion tecnica especifica del modelo original. La conversion a BurnPack preserva los valores de los tensores del checkpoint de origen y unicamente cambia el tipo de F16 a F32; no hay reentrenamiento ni calibracion. La utilidad `convert.sh` descarga el checkpoint fijado, verifica su recuento de bytes y hash SHA-256, regenera `rmvpe.bpk` y elimina los temporales.

## Capacidades

- Estimacion de frecuencia fundamental (F0) a partir de audio de voz mono a 16 kHz.
- Produccion de trayectorias de pitch utilizables como condicionamiento en generadores RVC.
- Clasificacion en 360 clases de pitch con umbral de voicing ajustable.
- Ejecucion en runtime Rust/Burn mediante el crate `maolan-vocal`, sin dependencia de PyTorch.
- Carga de pesos desde ruta local mediante `--rmvpe`, la variable de entorno `RMVPE_BPK` o `RvcConfig::rmvpe_path`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto.
- No soporta vision ni audio mas alla de la estimacion de pitch.
- No es un generador de conversion de voz: requiere un generador RVC y un encoder de voz complementario (`maolan/HuBERT-burn`).

## Casos de uso

- Pipeline de conversion de voz RVC en produccion: RMVPE aporta la trayectoria de F0 que condiciona al generador; su ejecucion en Rust/Burn permite integrarlo en servicios sin desplegar PyTorch.
- Herramientas de escritorio de edicion de voz: estimacion de pitch en tiempo de ejecucion para afinar o corregir entonacion, con pesos locales y sin descarga automatica desde el runtime.
- Analisis prosodico por lotes: extraccion de curvas de F0 sobre corpus de audio a 16 kHz para estudios de entonacion o sincronizacion labial.
- Preprocesado en pipelines de clonacion de voz: generacion de features de pitch antes de invocar al generador, con verificacion de integridad del modelo mediante SHA-256.
- Integracion en aplicaciones Rust nativas: uso del crate `maolan-vocal` como dependencia para incorporar estimacion de F0 sin FFI ni bindings de Python.
- Reproducibilidad y auditoria: la utilidad `convert.sh` permite reconstruir el artefacto desde el checkpoint fijado y comprobar hashes, util en entornos con requisitos de trazabilidad.
- Despliegue en entornos con recursos limitados: el artefacto de 0,34 GiB en F32 es manejable en CPU y en GPUs de gama media, aunque no se publican cifras de latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el artefacto de pesos ocupa 362.014.720 bytes en F32, por lo que la huella de memoria es moderada y compatible con CPU.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, cabria esperar ejecucion en GPUs consumer, pero no se confirma.
- Cabe en GPU consumer: probable por el tamano del artefacto, aunque no se documenta soporte ni rendimiento.
- Opciones de despliegue: runtime `maolan-vocal` (Rust/Burn) con pesos BurnPack; no se indica soporte de vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.
- Requisitos de build para reconstruir: Bash, curl y toolchain estable de Rust.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Licencia | Contexto / parametros | Notas |
|---|---|---|---|---|---|
| RMVPE (esta conversion, BurnPack) | Estimador de F0 | `.bpk` (Burn) | MIT con aviso adicional | 741 tensores F32; 128 mel, 360 clases | Ejecutable en Rust/Burn |
| RMVPE original (`lj1995/VoiceConversionWebUI`, `rmvpe.pt`) | Estimador de F0 | PyTorch `.pt` | MIT con aviso adicional | Mismo checkpoint de origen | Requiere PyTorch |
| `maolan/HuBERT-burn` | Encoder de voz | Burn | no disponible | no disponible | Componente complementario, no alternativa |

No se dispone de datos de rendimiento comparado entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- No es un generador de conversion de voz; usarlo como tal no produce resultados validos.
- Solo acepta audio mono a 16 kHz; otras frecuencias de muestreo requieren remuestreo previo.
- El umbral de voicing por defecto (0,03) puede no ser adecuado para todos los dominios de audio y requiere ajuste.
- La licencia inmediata es MIT, pero el LICENSE del repositorio de origen incluye un aviso en chino de uso de investigacion y responsabilidad del usuario; conviene revisarlo antes de uso comercial o redistribucion.
- El proyecto RMVPE original tiene su propia licencia y requisitos de atribucion; esta conversion no sustituye ni amplia los derechos sobre el modelo de origen.
- El runtime no descarga automaticamente el repositorio: hay que apuntar a los pesos locales y mantener `rmvpe.json` junto a `rmvpe.bpk`.
- No se documentan sesgos, tasas de alucinacion ni limitaciones por idioma; al operar sobre senal acustica, los sesgos provendrian del corpus de entrenamiento original, no descrito.
- No hay datos publicados de latencia, throughput ni precision en benchmarks, lo que dificulta estimar su comportamiento en produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema joven y con poca validacion externa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/maolandaw/RMVPE
- Checkpoint de origen (`rmvpe.pt`): https://huggingface.co/lj1995/VoiceConversionWebUI/blob/main/rmvpe.pt
- Licencia del repositorio de origen: https://huggingface.co/lj1995/VoiceConversionWebUI/blob/main/%E4%BD%BF%E7%94%A8%E9%9C%80%E9%81%B5%E5%AE%88%E7%9A%84%E5%8D%8F%E8%AE%AE-LICENSE.txt
- Implementacion original de RMVPE: https://github.com/Dream-High/RMVPE
- Crate `maolan-vocal`: https://crates.io/crates/maolan-vocal
- Encoder complementario: https://huggingface.co/maolan/HuBERT-burn
- CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/en/guides/cli
