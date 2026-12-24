# ELAINAy/duplex-voice-models

## Resumen

ELAINAy/duplex-voice-models es un repositorio de modelos de voz en modo full-duplex cuantizados y compilados como context binaries de Qualcomm QNN HTP, destinados a la aplicacion Android Duplex. El repositorio no contiene un modelo unico, sino un catalogo de variantes derivadas de dos familias de codigo abierto: MiniCPM-o 4.5 (la parte de voz full-duplex del modelo omni de 9B, en chino e ingles) y Moshi/Moshiko de Kyutai (7B, ingles, experimental). La aplicacion lee `catalog.json` y descarga las variantes desde la rama `main` de Hugging Face o desde un espejo como hf-mirror.com.

Cada variante esta atada a un SoC Qualcomm concreto (SM8850 o SM8975) y a una version determinada de QAIRT, de modo que los binarios solo cargan en ese hardware y entorno. El interes actual del repositorio es que ofrece una via practicable para ejecutar modelos de voz conversacional full-duplex de 7B y 9B de forma local en moviles Snapdragon, con cuantizacion LPBQ W4 en el LLM y W8 en los componentes de audio y vision.

El tamano total del repositorio es de 26,8 GB, distribuido entre las cuatro variantes publicadas (entre 4,71 GB y 7,02 GiB por variante). No hay informacion publicada sobre licencias especificas de las variantes compiladas mas alla de la etiqueta `other`, ni sobre benchmarks de latencia o calidad en el dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos de voz full-duplex (speech-to-speech): MiniCPM-o 4.5 con Whisper-medium como encoder de audio, Qwen3-8B como LLM que decide escuchar o hablar a cada segundo, TTS + CosyVoice2 en streaming y, en la variante v2, SigLIP para vision; Moshi/Moshiko con codec Mimi a 24 kHz y 80 ms por frame | 
| Parametros totales | MiniCPM-o 4.5: 9B declarados para el modelo omni (la parte de voz se apoya en Qwen3-8B). Moshiko: 7B. No se desglosa el numero de parametros de cada submodulo |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | LLM en LPBQ W4 (Temporal LPBQ W4 en Moshiko), Whisper/DiT/HiFT (y SigLIP en v2) en W8, DepFormer en W8, Mimi en W8/W4, TTS en CPU int8 |
| Idiomas soportados | MiniCPM-o 4.5: chino e ingles. Moshi/Moshiko: ingles. No se detallan mas idiomas |
| Licencia | `other` en el repositorio; modelos de origen: Apache-2.0 (MiniCPM-o 4.5, OpenBMB) y CC-BY-4.0 (Moshiko, Kyutai) |
| Formato de pesos | Context binaries de Qualcomm QNN HTP (no safetensors ni GGUF), agrupados por variante en directorios con `catalog.json` |

## Arquitectura y entrenamiento

El repositorio no entrena modelos propios: convierte y cuantiza modelos ya entrenados por terceros. En el caso de MiniCPM-o 4.5, la parte de voz combina Whisper-medium como reconocedor, Qwen3-8B como nucleo de decision que a cada segundo elige entre escuchar o hablar, y un sintetizador TTS con CosyVoice2 en modo streaming; la variante v2 para SM8975 anade SigLIP para entrada de imagen y soporte AR-128/256, lo que permite "ver imagenes" segun la model card. Las cuantizaciones asignadas son LPBQ W4 para el LLM, W8 para Whisper, DiT, HiFT y SigLIP, y TTS en CPU a int8.

Moshi/Moshiko, de Kyutai, es un modelo de dialogo de voz full-duplex de 7B con codec Mimi a 24 kHz y frames de 80 ms, capaz de escuchar y hablar a la vez; la variante `moshiko-lm-v4-lpbq4-sm8850` usa Temporal LPBQ W4 en el backbone y W8 en el DepFormer y W8/W4 en Mimi. La model card no aporta datos sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO. La innovacion tecnica destacable del repositorio es la compilacion a context binaries de QNN HTP por SoC y version de QAIRT, lo que implica que los pesos no son portables entre plataformas.

## Capacidades

- Dialogo de voz full-duplex: escucha y habla simultaneamente, con decision de turno a cada segundo en MiniCPM-o y frames de 80 ms en Moshiko.
- Speech-to-speech en streaming mediante TTS (CosyVoice2 en MiniCPM-o) y codec Mimi en Moshiko.
- Entrada de imagen en la variante `minicpmo45-v2-sm8975` mediante SigLIP.
- Conversacion bilingue chino-ingles en MiniCPM-o 4.5 y solo ingles en Moshi/Moshiko.
- Ejecucion en dispositivo con aceleracion HTP de Snapdragon, sin depender de la nube.
- Integracion con la aplicacion Duplex Android mediante descarga desde `catalog.json` en la rama `main`.

No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, matematica ni generacion de codigo; el uso previsto es exclusivamente de voz conversacional.

## Casos de uso

- Asistentes de voz conversacionales en movil: la aplicacion Duplex descarga el context binary correspondiente al SoC del terminal y ejecuta un modelo full-duplex local; MiniCPM-o 4.5 permite turnos bilingues chino-ingles sin enviar audio a la nube.
- Interacciones con interrupcion natural: al decidir escuchar o hablar a cada segundo (MiniCPM-o) o por frames de 80 ms (Moshiko), el usuario puede interrumpir al asistente a mitad de respuesta, util en asistentes de manos libres.
- Demos de investigacion sobre full-duplex en dispositivo: investigadores que trabajan en modelos de voz pueden desplegar Moshiko o MiniCPM-o en un terminal Snapdragon SM8850/SM8975 y comparar el comportamiento real con las versiones PyTorch de Kyutai y OpenBMB.
- Asistencia con entrada visual en movil: la variante `minicpmo45-v2-sm8975` con SigLIP admite consultas habladas sobre imagenes capturadas en el dispositivo.
- Traduccion conversacional informal chino-ingles para entornos sin conectividad, apoyandose en la cobertura bilingue de MiniCPM-o 4.5.
- Pruebas de rendimiento de cuantizacion LPBQ en HTP: el repositorio permite evaluar la calidad y el coste de LPBQ W4 en el LLM frente a los pesos originales en BF16 de los modelos de origen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Los binarios son context binaries de QNN HTP asociados a un SoC concreto: SM8850 (QAIRT 2.45.0.260326) o SM8975 (QAIRT 2.51.40.260930). No cargan en otro SoC ni con otra version de QAIRT.
- MiniCPM-o 4.5: variantes de 6,37 GB (SM8850), 6,41 GB (SM8975) y 7,02 GiB en la v2 con vision (SM8975).
- Moshi/Moshiko: 4,71 GB para SM8850.
- Tamano total del repositorio: 26,8 GB, por lo que conviene descargar solo la variante necesaria.
- VRAM: no disponible; se ejecuta sobre HTP de Snapdragon, no en GPU de escritorio, y la model card no indica requisitos de memoria del dispositivo.
- No cabe en GPU consumer: el formato QNN HTP es especifico de Qualcomm y no hay pesos safetensors o GGUF publicados.
- Opciones de despliegue: aplicacion Duplex Android con `catalog.json`; para desplegar en servidor o GPU habria que partir de los modelos originales openbmb/MiniCPM-o-4_5 o kyutai/moshiko-pytorch-bf16.
- Latencia y throughput en dispositivo: no disponibles.

## Comparativa con modelos similares

| Aspecto | ELAINAy/duplex-voice-models (MiniCPM-o 4.5 y Moshiko) | kyutai/moshiko-pytorch-bf16 | openbmb/MiniCPM-o-4_5 | modelos full-duplex tipo Moshi original |
|---|---|---|---|---|
| Parametros | 9B (MiniCPM-o 4.5) / 7B (Moshiko) | 7B | 9B omni | 7B |
| Contexto | No disponible | No disponible | No disponible | No disponible |
| Formato | Context bindings QNN HTP | Pesos PyTorch BF16 | Pesos PyTorch | Pesos PyTorch |
| Plataforma | Snapdragon SM8850/SM8975 | GPU de escritorio o servidor | GPU de escritorio o servidor | GPU de escritorio o servidor |
| Licencia | other (forzada por QAIRT); origenes Apache-2.0 y CC-BY-4.0 | CC-BY-4.0 | Apache-2.0 | Depende de la fuente |
| Disponibilidad | 0 descargas, 1 me gusta, repo creado en 2026 | Referencia publica de Kyutai | Referencia publica de OpenBMB | No disponible |

## Limitaciones y advertencias

- Portabilidad nula entre SoCs: cada context binary esta atado al SoC y a la version de QAIRT listados en la model card; como muestra, la variante SM8850 no servira en SM8975 y viceversa.
- Licencia ambigua: la model card indica `other` sin texto de licencia especifico; las licencias de origen (Apache-2.0 y CC-BY-4.0) no resuelven por si solas el uso de los binarios compilados y requieren revision antes de uso comercial.
- Moshiko se describe como experimental y solo en ingles; MiniCPM-o 4.5 se limita a chino e ingles.
- Riesgo de alucinacion en un modelo de voz que decide a cada segundo si habla o escucha: no hay publicados datos de calidad ni de fiabilidad de turnos.
- Repositorio con 0 descargas y 1 me gusta, por lo que no hay evidencia de uso en produccion ni de evaluacion independiente.
- Los requisitos de memoria del dispositivo y el rendimiento real no estan documentados; sin dispositivo cualificado no es posible ejecutarlo.
- La ausencia de datos de entrenamiento y de benchmarks impide estimar el comportamiento frente a las versiones originales en BF16.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ELAINAy/duplex-voice-models
- Modelo origen MiniCPM-o 4.5 (OpenBMB): https://huggingface.co/openbmb/MiniCPM-o-4_5
- Modelo origen Moshiko (Kyutai): https://huggingface.co/kyutai/moshiko-pytorch-bf16
- Espejo mencionado en la model card: https://hf-mirror.com
