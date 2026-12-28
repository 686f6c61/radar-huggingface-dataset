# Henley04/FCSinger

## Resumen

FCSinger es un modelo de síntesis de voz cantada (singing voice synthesis, SVS) no autorregresivo y guiado por partitura, publicado por el usuario Henley04 en Hugging Face bajo licencia Apache-2.0. Resuelve el problema de generar audio cantado a partir de una partitura (fonemas, duraciones y pitch) y una referencia de timbre de cantante, sin necesidad de pasar por un proceso de difusión en la inferencia ni de reentrenar el modelo para cada voz nueva. Su característica diferencial es el control de timbre en modo zero-shot: basta una referencia vocal seca de aproximadamente 4 segundos para transferir la identidad de un cantante arbitrario.

Técnicamente es un sistema híbrido compuesto por un backbone acústico local bidireccional de 4 capas Transformer (`d_model=160`) con 8 bloques ResBlock1D y un refinador mel de 3 bloques sin F0, seguido de un vocoder VAE-SiFiGAN congelado de 20,7 millones de parámetros. El modelo opera a 200 Hz de tasa de trama acústica (5 ms por trama) y genera audio a 24 kHz con hop 120, usando representación log-mel de 80 dimensiones en dB. El repositorio ocupa 0,2 GB y el checkpoint liberado pesa 109,8 MB.

El modelo es relevante ahora por el auge de pipelines de generación musical y de doblaje que requieren voces sintéticas personalizables sin coste de entrenamiento por cantante, y porque ofrece una alternativa determinista y de baja latencia frente a los enfoques generativos basados en difusión, con un consumo de recursos muy contenido (27,4 millones de parámetros de renderizado en inferencia).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional local de 4 capas (`d_model=160`) + 8 ResBlock1D + refinador mel de 3 bloques; vocoder VAE-SiFiGAN congelado; no autorregresiva, sin difusión en inferencia |
| Parámetros totales | 27.403.572 parámetros de renderizado en inferencia (pila acústica + vocoder de 20.684.574); excluye el codificador BYOL congelado de 5.288.548 parámetros |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (ventanas de 4 segundos y 800 tramas por segmento en adaptación de identidad) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Japonés (principal) y un conjunto reducido de vocales inglesas; chino no soportado |
| Licencia | Apache-2.0 |
| Formato de pesos | Checkpoint PyTorch `.pt` (`fc_singer_p1_byol_direct_8000_heldout.pt`, 109.802.611 bytes, formato `fc_singer_inference_direct_v1`); no se distribuye en GGUF ni safetensors |

## Arquitectura y entrenamiento

El componente acústico combina un backbone Transformer bidireccional local de 4 capas con dimensión de modelo 160, ocho bloques ResBlock1D y un refinador mel de tres bloques que no depende de F0. El control de timbre se realiza mediante un codificador de identidad BYOL congelado que produce un vector de 1000 dimensiones, proyectado por una capa `Linear(1000→256)` entrenable (`byol_proj`, 256.256 parámetros) seguida de normalización L2 y modulación FiLM sobre el hablante. La proyección es directa, sin puente de identidad intermedio, lo que sustituye a la versión anterior de 192 dimensiones (`IdentityBridge`). El vocoder es un VAE-SiFiGAN congelado de 20.684.574 parámetros. El vocabulario consta de 64 símbolos IPA: 6 eventos reservados y 58 símbolos IPA.

En cuanto a los datos, el autor no publica los corpus concretos, solo su duración: el backbone acústico se entrenó con aproximadamente 15 horas efectivas de clips cantados alineados con partitura (18.296 segmentos, 53 cantantes) derivadas de unas 48,9 horas de audio nominal, seleccionando el checkpoint en el paso 50.000 con EMA decay 0,9995. La adaptación de identidad se realizó en 8.000 pasos bajo protocolo estricto de cantante no visto (3 cantantes de desarrollo y 3 de test excluidos de ambas etapas; 47 cantantes de entrenamiento y 11.618 segmentos, incluidos 2.643 clips de frase corta), con ventanas de 4 segundos y 800 tramas por segmento. El modelo depende en inferencia de dos artefactos externos descargados de ModelScope: `vaesifigan.pkl` (repositorio `syxppp/vae-sifigan-svs`, licencia MIT) y `byol/model.ts` (repositorio `syxppp/singer-identity-byol`, licencia MIT).

## Capacidades

- Síntesis de voz cantada guiada por partitura a 200 Hz de tasa de trama y 24 kHz de audio de salida.
- Generación no autorregresiva y sin difusión en inferencia, lo que implica un coste de cómputo determinista por segmento.
- Transferencia zero-shot de timbre de cantante con una referencia vocal seca de unos 4 segundos.
- Control de identidad mediante proyección directa 1000→256 y modulación FiLM sobre el hablante.
- Soporte de japonés como idioma principal y de un subconjunto pequeño de vocales inglesas mediante un vocabulario de 64 símbolos IPA.
- No se documenta soporte de tool calling, function calling, comportamiento de agente ni razonamiento multi-paso.
- No se documentan capacidades de visión, audio de entrada distinto de la referencia de timbre, ni modo de pensamiento.

## Casos de uso

- Generación de voces para demos musicales: dado un MIDI o partitura con fonemas y duraciones, el modelo renderiza la línea vocal a 24 kHz sin entrenamiento adicional por cantante, lo que permite prototipar arreglos vocales en minutos.
- Doblaje y localización de canciones al japonés: el vocabulario IPA orientado a japonés y el control de timbre zero-shot permiten mantener una identidad vocal coherente entre tomas usando una referencia seca de 4 segundos.
- Sustitución de cantante en producción musical: con el protocolo de adaptación BYOL y la proyección `byol_proj`, se puede ajustar la identidad vocal a un cantante concreto sin reentrenar el backbone acústico ni el vocoder.
- Investigación en SVS: la arquitectura no autorregresiva y sin difusión sirve como línea base reproducible para comparar calidad mel y fidelidad de identidad frente a modelos generativos, con un checkpoint de 109,8 MB.
- Integración en herramientas de karaoke o aplicaciones de aficionados: el tamaño reducido (27,4 millones de parámetros de renderizado) permite ejecutar la inferencia en GPU de consumo con latencia baja por segmento.
- Generación de coros y pistas de acompañamiento vocal: la representación log-mel de 80 dimensiones y la tasa de 200 Hz facilitan la renderización por frases que se mezclan posteriormente en un DAW.
- Evaluación de identidad vocal: el codificador BYOL congelado de 1000 dimensiones y la proyección normalizada pueden reutilizarse para medir similitud de timbre en experimentos de verificación de cantante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint liberado pesa 109,8 MB y el conjunto de parámetros de renderizado es de 27,4 millones, por lo que el peso en FP32 ronda los 110 MB y en FP16 unos 55 MB, a lo que se suman las activaciones del vocoder VAE-SiFiGAN (20,7 millones de parámetros) y del codificador BYOL congelado (5,3 millones de parámetros).
- GPU recomendadas: no disponibles en la documentación; por el tamaño del modelo, cabría en cualquier GPU de consumo con al menos 2-4 GB de VRAM libre, aunque no se especifica.
- Cabe en GPU de consumo: previsiblemente sí, dado el reducido número de parámetros, pero no hay confirmación del autor.
- Opciones de despliegue: el autor solo documenta el repositorio de inferencia `Henley04/FCSinger-Inference` con CLI y API de Python; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia, el propio autor cita el artículo de identidad de cantante BYOL de Sony CSL (Torres et al., ISMIR 2023) y la release de VAE-SiFiGAN, pero no ofrece métricas comparativas frente a otros sistemas de SVS.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FCSinger | 27,4 M (renderizado) | No disponible | Sin benchmarks publicados | Apache-2.0 | Hugging Face y ModelScope |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El vocabulario IPA de 64 símbolos no cubre fonemas chinos; el chino no está soportado.
- La transferencia zero-shot de timbre funciona con referencias vocales secas de unos 4 segundos; referencias muy ruidosas o procesadas degradan la similitud de identidad.
- La calidad de la síntesis de formato largo puede degradarse hacia el final; se recomienda renderizar por frases o usar segmentos moderados.
- El author no otorga permiso explícito para la suplantación de identidad de personas reales; el uso debe ser responsable.
- No hay datos publicados de sesgos, riesgo de alucinación (en un modelo de audio, artefactos o desviaciones de pitch) ni de rendimiento en condiciones de producción.
- El modelo depende de dos artefactos externos descargados en inferencia (`vaesifigan.pkl` y `byol/model.ts`, ambos MIT); la disponibilidad de estos repositorios en ModelScope condiciona el funcionamiento.
- La licencia Apache-2.0 del modelo no exime de las obligaciones de atribución de los componentes de terceros citados (BYOL de Sony CSL y VAE-SiFiGAN).
- El checkpoint liberado sustituye a `fc_singer_p1_byol_4000.pt`; el repositorio de inferencia rechaza explícitamente el formato antiguo, por lo que versiones desactualizadas del código fallarán.
- El número de descargas (33) y de likes (1) indica una adopción muy reducida, sin validación comunitaria de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Henley04/FCSinger
- Código de inferencia: https://github.com/Henley04/FCSinger-Inference
- Espejo en ModelScope: https://www.modelscope.cn/models/syxppp/FCSinger
- Vocoder VAE-SiFiGAN: https://www.modelscope.cn/models/syxppp/vae-sifigan-svs
- Codificador de identidad BYOL: https://www.modelscope.cn/models/syxppp/singer-identity-byol
- Artículo de referencia citado (Torres et al., ISMIR 2023) sobre BYOL singer-identity: no disponible con enlace directo en la información proporcionada.
