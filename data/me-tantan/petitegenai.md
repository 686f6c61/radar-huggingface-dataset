# me-tantan/petiteGenAI

## Resumen

petiteGenAI es un paquete distribuible para Windows que empaqueta un entorno local de generación de imágenes texto-a-imagen basado en el modelo Anima de circlestone-labs, cuantizado en GGUF y ejecutado sobre stable-diffusion.cpp con backend Vulkan. No es un modelo entrenado desde cero por el autor (me-tantan), sino una distribución lista para usar que agrupa pesos cuantizados, codificador de texto, VAE, LoRA de aceleración y scripts de arranque por lotes.

El objetivo es ofrecer generación de imágenes offline sin instalar Git ni Python, ejecutable incluso desde un USB y con un requisito de VRAM de tan solo 4 GB, lo que permite usarlo en GPU de gama baja o incluso en gráficas integradas con tiempos de generación lentos. El repositorio de Hugging Face contiene el peso cuantizado `anima_baseV10_q6_K.gguf` y suma 24,3 GB de tamaño total.

La relevancia actual reside en su enfoque de despliegue: demuestra que un modelo de difusión de la familia Anima/SDXL puede ejecutarse en hardware modesto mediante cuantización GGUF y LoRA turbo, con una interfaz web local servida en `127.0.0.1:1234`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion texto-a-imagen (base: circlestone-labs/Anima v1.0); codificador de texto Qwen3-0.6B-Base; VAE sdxl-vae-fp16-fix |
| Parametros totales | 2.091.068.928 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica a un modelo de difusion; el prompt se procesa por el codificador de texto) |
| Tipos de cuantizacion | GGUF (incluye q6_K; el paquete permite convertir safetensors a GGUF mediante script) |
| Idiomas soportados | japones (etiqueta de la model card); los prompts de entrada solo se admiten en ingles |
| Licencia | unknown en el Hub; el peso Anima incluido se rige por CircleStone Non-Commercial License |
| Formato de pesos | GGUF (pesos principales); safetensors para modelos derivados Anima/SDXL y LoRA |

## Arquitectura y entrenamiento

petiteGenAI no entrena un modelo propio: es una capa de empaquetado y cuantizacion sobre Anima v1.0 de circlestone-labs. La arquitectura subyacente es un modelo de difusion texto-a-imagen de la familia Anima, con un codificador de texto Qwen3-0.6B-Base, un VAE derivado de `madebyollin/sdxl-vae-fp16-fix` (corregido para evitar NaN en FP16) y soporte de LoRA. La inferencia se realiza con stable-diffusion.cpp en su variante Vulkan, y la interfaz es el webUI de ese mismo proyecto.

El paquete incorpora además un LoRA de aceleracion (`anima-turbo-lora-v0.2`) que reduce los pasos de muestreo a un rango de 4 a 12 y el CFG Scale a 1,0-2,0, con lo que el tiempo de generacion se reduce a menos de la mitad. Para modelos SDXL se incluye `dmd2_sdxl_4step_lora_fp16` y se recomienda el metodo de muestreo `lcm`. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generacion de imagenes texto-a-imagen a partir de prompts en ingles (unico idioma de entrada admitido).
- Ejecucion local y completamente offline, sin conexion a red.
- Soporte de LoRA: carga de LoRA adicionales mediante el boton Add LoRA del webUI y uso de palabras disparadoras en el prompt.
- Compatibilidad con modelos derivados de Anima y de SDXL en formato safetensors fp16/bf16 o su version GGUF (no admite fp8, mxfp8 ni int8).
- Conversion integrada de safetensors a GGUF mediante script por lotes para adaptar modelos a GPU con 4 GB de VRAM.
- Generacion de scripts de arranque especificos para modelos Anima y SDXL.
- Modo de generacion acelerada con LoRA turbo (Steps 4-12, CFG 1,0-2,0).
- Portabilidad: ejecutable desde USB y sin necesidad de instalar Git ni Python.
- No dispone de tool calling, razonamiento multi-paso, agentes, vision ni audio: es exclusivamente un pipeline text-to-image.

## Casos de uso

- Generacion de ilustraciones offline en estaciones de trabajo sin acceso a internet: el paquete se descomprime y se lanza con un archivo por lotes, sin dependencias de red ni de servidores externos.
- Prototipado rapido de conceptos artisticos en equipos de gama baja: con 4 GB de VRAM y el LoRA turbo, un portatil con GPU integrada puede generar imagenes a baja resolucion y pocos pasos para validar ideas.
- Uso en entornos educativos o de demostracion: al no requerir Git ni Python y poder ejecutarse desde USB, se puede distribuir en aulas o talleres sin modificar el sistema del alumno.
- Personalizacion de estilos mediante LoRA: un ilustrador puede cargar LoRA propios en la carpeta `loras` y combinarlos con el modelo base Anima para obtener estilos consistentes en series de imagenes.
- Migracion de flujos SDXL a hardware modesto: el script de conversion a GGUF permite cuantizar modelos SDXL propios (por ejemplo, WAI-illustrious-SDXL) y ejecutarlos en GPU con 4 GB de VRAM.
- Generacion de recursos graficos para prototipos de aplicaciones o videojuegos en local, sin coste de API y sin enviar prompts a servicios externos.
- Evaluacion comparativa de modelos Anima y SDXL: el webUI permite alternar entre modelos derivados verificados (anima preview3 base, WAI ANIMA, copycat-anima, WAI-illustrious-SDXL v16.0, WAI-REALISM-Illustrious v1.0) para comparar resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card si incluye datos cualitativos de compatibilidad hardware: se ha verificado generacion correcta en Ryzen 5 8400F + RTX 4070, Ryzen 5 5500GT + Radeon RX 9060 XT, Ryzen 5 5500GT con Radeon Graphics integrada (lento), Ryzen 5 3400G + RX Vega 11 (lento), Core i3-12100F + Intel Arc A310 (lento), Core i7-4770 + GTX 970 (lento) y Core i5-8400 + Intel UHD Graphics 630 (muy lento). No se proporcionan cifras de latencia ni de throughput.

## Requisitos de hardware

- VRAM: minimo 4 GB en GPU compatible con Vulkan; el peso `anima_baseV10_q6_K.gguf` esta cuantizado para caber en ese presupuesto.
- RAM: 16 GB o mas.
- Almacenamiento: 4 GB o mas en SSD (tambien valido HDD o USB); el repositorio completo ocupa 24,3 GB.
- Sistema operativo: Windows 10 u 11, con Visual C++ Redistributable 14.0 o superior (`vc_redist.x64.exe`).
- GPU recomendadas: RTX 4070, Radeon RX 9060 XT y superiores para generacion rapida; GTX 970, Intel Arc A310, RX Vega 11 y graficas integradas funcionan pero con tiempos lentos.
- Cabe en GPU de consumo: si, desde GTX 970 o graficas integradas con Vulkan, aunque con rendimiento reducido.
- Opciones de despliegue: stable-diffusion.cpp (backend Vulkan) con su webUI; el paquete incluye scripts `.bat` de arranque. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un pipeline text-to-image.
- Latencia y throughput: no disponibles; la model card solo indica que el LoRA turbo reduce el tiempo de generacion a menos de la mitad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| petiteGenAI (Anima v1.0 GGUF q6_K) | 2.091.068.928 | no aplica | no disponible | unknown en Hub; peso Anima bajo CircleStone Non-Commercial License | Hugging Face, paquete Windows |
| circlestone-labs/Anima v1.0 | no disponible | no aplica | no disponible | CircleStone Non-Commercial License | Hugging Face y Civitai |
| SDXL (por ejemplo WAI-illustrious-SDXL v16.0) | no disponible | no aplica | no disponible | no disponible | Hugging Face / Civitai, compatible con el paquete |

La comparativa se limita a la familia Anima y SDXL, que son las que el paquete soporta explicitamente. No se dispone de datos de benchmarks que permitan comparar rendimiento entre ellas.

## Limitaciones y advertencias

- La licencia del repositorio figura como `unknown` en el Hub; el peso Anima incluido esta sujeto a la CircleStone Non-Commercial License, por lo que el uso comercial puede estar restringido. Conviene revisar los terminos completos antes de un despliegue comercial.
- Los prompts solo se admiten en ingles; la etiqueta de idioma `ja` de la model card refleja la documentacion, no la capacidad multilingue del modelo.
- No todos los modelos derivados de Anima y SDXL funcionan correctamente; solo se han verificado los listados en la model card.
- Los formatos fp8, mxfp8 e int8 no son compatibles; solo se admiten fp16, bf16 y sus cuantizaciones GGUF.
- Riesgo de alucinacion visual y artefactos propios de modelos de difusion, especialmente con pocos pasos de muestreo o CFG bajo.
- En sistemas antiguos o con graficas integradas, el rendimiento puede ser muy bajo; la model card recomienda reducir resolucion y pasos en esos casos.
- Requiere Visual C++ Redistributable 14.0 o superior; sin el, el arranque falla con errores de DLL (`MSVCP140.dll`).
- El webUI puede no abrirse si el terminal tarda mas de 5 segundos en arrancar; en ese caso hay que recargar manualmente `http://127.0.0.1:1234/`.
- Las imagenes generadas no se guardan automaticamente; hay que descargarlas manualmente desde el webUI.
- La distribucion esta orientada exclusivamente a Windows 10/11; no se documenta soporte para Linux ni macOS.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/me-tantan/petiteGenAI
- Modelo base Anima (Hugging Face): https://huggingface.co/circlestone-labs/Anima
- Modelo base Anima (Civitai): https://civitai.com/models/2458426/anima
- stable-diffusion.cpp: https://github.com/leejet/stable-diffusion.cpp
- Codificador de texto Qwen3-0.6B-Base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- VAE sdxl-vae-fp16-fix: https://huggingface.co/madebyollin/sdxl-vae-fp16-fix
- LoRA DMD2 Speed LoRA SDXL (Civitai): https://civitai.com/models/1608870/dmd2-speed-lora-sdxl-pony-illustrious?modelVersionId=1820946
- Visual C++ Redistributable (Microsoft, japones): https://learn.microsoft.com/ja-jp/cpp/windows/latest-supported-vc-redist?view=msvc-170#latest-supported-redistributable-version
- Visual C++ Redistributable (Microsoft, ingles): https://learn.microsoft.com/en-us/cpp/windows/latest-supported-vc-redist?view=msvc-170#latest-supported-redistributable-version
