# dad-vibes/Mistral-Medium-3.5-128B-vision-rad

## Resumen

Mistral-Medium-3.5-128B-vision-rad es un sidecar de pesos publicado por el usuario dad-vibes que aporta la torre de visión Pixtral al contenedor de texto cuantizado `dad-vibes/Mistral-Medium-3.5-128B-Q4_K_M-rad`. No es un modelo completo: es un fichero de 5.358.616.576 bytes (`mistral-medium-3.5-pixtral-sidecar.rad`) que el motor de inferencia Radiance, y su fork para Windows Brilliance (AMD RDNA4, HIP), carga junto al modelo principal para habilitar entrada de imagen en un pipeline image-text-to-text.

El sidecar contiene 294 pesos en bf16: la torre Pixtral de 48 capas con anchura 1664 y RoPE 2D, su patch merger 2×2 y el proyector a la anchura del modelo de texto (12288), más 36 claves de metadatos de visión. Los pesos provienen del mmproj bf16 de bartowski para Mistral Medium 3.5. El modelo base es `mistralai/Mistral-Medium-3.5-128B`, de Mistral AI, distribuido bajo Modified MIT License con restricción para empresas con ingresos consolidados mensuales superiores a 20 millones de dólares.

Su relevancia es acotada pero concreta: permite dar capacidades de visión a un modelo de 128B cuantizado en Q4_K_M (78.407.712.768 bytes) sin reescribir el fichero del modelo, en un entorno de inferencia local sobre GPU AMD RDNA4. El estado es preview dentro de Brilliance 0.4.1 (publicado el 2026-12-07) y el repositorio no registra descargas ni likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Torre de visión Pixtral (48 capas, anchura 1664, RoPE 2D) con patch merger 2×2 y proyector a anchura 12288; sidecar de visión sobre Mistral Medium 3.5 (arquitectura del modelo de texto no disponible) |
| Parametros totales | 294 tensores bf16 en el sidecar; el modelo de texto base se denomina 128B en el nombre del repositorio (cifra no verificada en la información disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K en el perfil `mistral-medium-35-4card-b32-vision` de Brilliance 0.4.1 |
| Tipos de cuantizacion | Sidecar en bf16; el contenedor de texto asociado es Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Modified MIT License (attribution required; sin derechos para empresas con ingresos globales consolidados mensuales superiores a 20 millones de dólares) |
| Formato de pesos | `.rad` (formato del motor Radiance/Brilliance); el mmproj de origen es GGUF |

## Arquitectura y entrenamiento

El sidecar encapsula la torre de visión Pixtral de Mistral Medium 3.5: 48 capas de transformer con anchura 1664 y RoPE 2D, un patch merger 2×2 y un proyector que mapea las representaciones visuales a la anchura 12288 del modelo de texto. Los pesos están en bf16 y provienen de la conversión mmproj de bartowski (`bartowski/mistralai_Mistral-Medium-3.5-128B-GGUF`, commit `76e46d96`), empaquetados con la herramienta `rad-sidecar <model .rad> --mmproj <mmproj .gguf>` de Brilliance.

No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación (RLHF/DPO) del modelo base. En el plano de inferencia, el sidecar se integra mediante el plugin `mistral3` de Brilliance, que añade la ruta de imagen y los sidecars de extensión. El perfil recomendado para visión (`mistral-medium-35-4card-b32-vision`) sirve una petición a la vez con contexto de 32K y desactiva el drafter EAGLE; el perfil solo texto (`mistral-medium-35-4card-b32`) sí usa EAGLE para decodificación especulativa.

## Capacidades

- Entrada de imagen en pipelines image-text-to-text: lectura de texto en imágenes (en la comprobación del autor, una imagen de texto se respondió como "HELLO 42").
- Descripción de formas y colores: una imagen de formas se respondió como "a blue circle and a green square"; un cuadrado rojo se identificó como rojo sólido.
- Integración con el modelo de texto Mistral Medium 3.5 para generación multimodal (razonamiento, código y matemáticas dependen del contenedor de texto, no del sidecar).
- Funcionamiento con el contenedor Q4_K_M específico `dad-vibes/Mistral-Medium-3.5-128B-Q4_K_M-rad`; el motor rechaza cualquier otro fichero de modelo.
- Soporte en Brilliance 0.4.1 mediante el perfil `mistral-medium-35-4card-b32-vision`.
- Tool calling, agentes, modo thinking y capacidades multilingües: no disponibles en la información proporcionada (dependen del modelo base).

## Casos de uso

- Descripción de imágenes en local sobre GPU AMD RDNA4: el sidecar permite pasar imágenes al modelo de texto en un entorno HIP/RDNA4 con cuatro Radeon AI PRO R9700, sin depender de servicios en la nube.
- Extracción de texto de capturas y documentos escaneados: la comprobación del autor demuestra lectura de texto en imagen ("HELLO 42"), útil para digitalizar etiquetas, tickets o capturas de pantalla en un pipeline de 32K de contexto.
- Clasificación visual sencilla: identificación de formas, colores y objetos básicos ("a blue circle and a green square"), aplicable a tareas de verificación de imágenes en procesos internos.
- Asistencia multimodal en escritorio Windows: al estar integrado en Brilliance (fork de Radiance para Windows), encaja en flujos de trabajo locales con una sola petición simultánea y contexto de 32K.
- Evaluación y prototipado de inferencia multimodal en AMD: útil para investigadores que quieran probar la ruta de imagen del plugin `mistral3` en RDNA4 antes de adoptar un stack estable.
- Comparación de fidelidad de la torre de visión: el autor verificó que la misma ruta de imagen en Ministral 3 3B coincide palabra por palabra con Hugging Face transformers, lo que sirve como referencia para validar conversiones de mmproj.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento aportados por el autor son operativos: aproximadamente 0,7–1,1 s por imagen con la torre residente en las tarjetas, y un máximo de 27,8 GiB de VRAM por tarjeta en cuatro Radeon AI PRO R9700 con tensor parallel 4. El autor advierte de que las imágenes muy grandes son lentas porque un kernel del encoder toma una ruta escalar a la anchura de cabeza de esta torre (104).

## Requisitos de hardware

- VRAM estimada: hasta 27,8 GiB por tarjeta medidos en la configuración de referencia (cuatro Radeon AI PRO R9700, tensor parallel 4); el sidecar pesa 5,36 GB y el contenedor de texto Q4_K_M 78,4 GB.
- GPU recomendadas: Radeon AI PRO R9700 (RDNA4) en configuración de cuatro tarjetas con tensor parallel 4, que es la configuración verificada por el autor.
- GPU consumer: no hay datos de funcionamiento en GPU consumer; el motor Radiance/Brilliance está orientado a AMD RDNA4 con HIP.
- Opciones de despliegue: Brilliance 0.4.1 (fork de Radiance para Windows) con el perfil `mistral-medium-35-4card-b32-vision`; descarga mediante `serve.ps1 mistral-medium-35-4card-b32-vision -Fetch` o `hf download dad-vibes/Mistral-Medium-3.5-128B-vision-rad --local-dir mistral-medium-3.5-vision` seguido de `sha256sum -c`.
- Throughput y latencia: 0,7–1,1 s por imagen; una petición a la vez con contexto de 32K y drafter EAGLE desactivado en el perfil de visión.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Visión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-Medium-3.5-128B-vision-rad (sidecar) | 294 tensores bf16 (torre Pixtral) | 32K (perfil de visión) | Sí, vía sidecar | Modified MIT (límite 20 M USD/mes) | Hugging Face, preview en Brilliance 0.4.1 |
| Mistral-Medium-3.5-128B-Q4_K_M-rad (contenedor de texto) | 128B (según nombre) | 32K | No sin sidecar | Modified MIT | Hugging Face |
| mistralai/Mistral-Medium-3.5-128B (base) | 128B (según nombre) | no disponible | No (el sidecar aporta Pixtral) | Modified MIT | Hugging Face |
| Ministral 3 3B (referencia de validación) | 3B (según nombre) | no disponible | Sí (ruta de imagen validada) | no disponible | no disponible |

La comparativa se limita a los artefactos citados en la información disponible; no hay datos de benchmarks que permitan comparar rendimiento entre ellos.

## Limitaciones y advertencias

- El sidecar solo funciona con el contenedor `dad-vibes/Mistral-Medium-3.5-128B-Q4_K_M-rad` (78.407.712.768 bytes); el motor rechaza cualquier otro fichero de modelo.
- Estado preview: requiere Brilliance 0.4.1 (2026-12-07) y el perfil `mistral-medium-35-4card-b32-vision`; no se ha validado en versiones anteriores.
- Las imágenes se redimensionan a un máximo de 1540 px en el lado más largo.
- Las imágenes muy grandes son lentas: un kernel del encoder usa ruta escalar a la anchura de cabeza 104 de esta torre.
- El token `[IMG_BREAK]` utiliza el embedding de texto de 4 bits del modelo, lo que puede introducir diferencias frente a un embedding en precisión completa.
- El perfil de visión sirve una sola petición a la vez y desactiva el drafter EAGLE, con contexto limitado a 32K.
- Restricción de licencia: Modified MIT con atribución obligatoria y sin derechos para empresas con ingresos globales consolidados mensuales superiores a 20 millones de dólares; los mismos términos aplican a esta derivada.
- No hay información sobre sesgos, riesgo de alucinación ni idiomas soportados del modelo base en la información proporcionada.
- Repositorio sin descargas ni likes en el momento de la consulta; soporte comunitario no demostrado.

## Enlaces

- Hugging Face: https://huggingface.co/dad-vibes/Mistral-Medium-3.5-128B-vision-rad
- Contenedor de texto asociado: https://huggingface.co/dad-vibes/Mistral-Medium-3.5-128B-Q4_K_M-rad
- Modelo base: https://huggingface.co/mistralai/Mistral-Medium-3.5-128B
- mmproj de origen: https://huggingface.co/bartowski/mistralai_Mistral-Medium-3.5-128B-GGUF (commit `76e46d96`)
- Motor Brilliance: https://github.com/adamczhang/Brilliance
- Release Brilliance 0.4.1: https://github.com/adamczhang/Brilliance/releases/tag/v0.4.1
