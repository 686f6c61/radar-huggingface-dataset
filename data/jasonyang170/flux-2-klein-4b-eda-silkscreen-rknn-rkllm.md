# JasonYANG170/FLUX.2-klein-4B-EDA-Silkscreen-RKNN-RKLLM

## Resumen

FLUX.2-klein-4B-EDA-Silkscreen-RKNN-RKLLM es un paquete de despliegue publicado por JasonYANG170 que adapta el modelo de generacion de imagenes FLUX.2-klein-4B (3.875.544.576 parametros) a un flujo de trabajo especifico de diseño electronico: dado el panel superior de una placa PCB y una ilustracion base, calcula la zona imprimible, encuadra la imagen respetando bordes de placa, pads, taladros, componentes y serigrafia existente, y exporta un PNG transparente importable en EasyEDA Professional (嘉立创 EDA 专业版).

El repositorio combina tres piezas: un modelo de regresion de encuadre compilado a RKNN (FP16) para las NPU de RK3576 y RK3588, un modelo de lenguaje Qwen3-4B en formato RKLLM para expandir prompts en chino, y los pesos completos de FLUX.2-klein-4B para la generacion final de imagen. La inferencia de FLUX se ejecuta en CPU ARM64, mientras que la regresion de layout y la expansion de prompt usan la NPU.

Su relevancia radica en que demuestra un pipeline completo y reproducible de IA generativa sobre SoC Rockchip de gama media, con artefactos precompilados (RKNN, RKLLM, ONNX, GGUF), programa ARM64 y dependencias offline, destinado a fabricantes que quieren generar artefactos de serigrafia personalizados en placas sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FLUX.2-klein-4B (modelo de difusion texto-a-imagen / imagen-a-imagen) complementado con un modelo de regresion de layout exportado a ONNX/RKNN y Qwen3-4B como expansor de prompts |
| Parametros totales | 3.875.544.576 (pesos completos de FLUX.2-klein-4B, segun metadatos del Hub); Qwen3-4B adicional para prompt expansion |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | RKLLM: W4A16 G128 (RK3576) y W8A8 (RK3588); RKNN de layout en FP16; pesos FLUX en precision original sin cuantizar indicada |
| Idiomas soportados | zh (chino) |
| Licencia | no disponible |
| Formato de pesos | safetensors (FLUX), RKNN (layout), RKLLM (Qwen3-4B), ONNX (modelo de layout), GGUF (etiqueta del repo) |

## Arquitectura y entrenamiento

El sistema se compone de dos etapas diferenciadas. La primera es un modelo de regresion de encuadre, exportado a ONNX y compilado a RKNN para RK3576 y RK3588 en precision FP16. Este modelo predice 91 coeficientes que definen la transformacion geometrica de encuadre de la ilustracion dentro de las zonas imprimibles de la placa. La extraccion de features, el recorte y la revision de espaciado se realizan en CPU. La segunda etapa es FLUX.2-klein-4B, que recibe la ilustracion encuadrada y el prompt expandido para producir la imagen final; su codificacion de texto, muestreo y decodificacion corren en CPU ARM64.

El prompt puede expandirse mediante un Qwen3-4B cuantizado con RKLLM (W4A16 G128 con 2 nucleos NPU en RK3576, 4,82 GB; W8A8 con 3 nucleos NPU en RK3588, 2,93 GB en RK3576 y 4,82 GB en RK3588 segun la tabla publicada). Los archivos RKLLM se exportaron con RKLLM-Toolkit 2.0.0. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

El repositorio incluye validacion frente a NumPy: cinco inputs de prueba, error absoluto maximo inferior a 0,00082 en los dos objetivos simulados (RK3576 y RK3588), y coincidencia byte a byte de los PNG generados. No hay validacion en placa fisica.

## Capacidades

- Generacion de imagenes condicionada por placa: encuadra una ilustracion dentro de las zonas imprimibles respetando pads, taladros, componentes y serigrafia existente.
- Regresion geometrica de layout: predice 91 coeficientes de encuadre por placa a partir del panel superior y una imagen base.
- Exportacion a PNG transparente importable en EasyEDA Professional con medidas especificas (ejemplo: 44 x 22 mm).
- Expansion de prompts en chino mediante Qwen3-4B RKLLM (opcional, con `--expand`).
- Ejecucion en NPU Rockchip: RK3576 y RK3588 para layout y para RKLLM; FLUX en CPU ARM64.
- Flujo offline: todo el paquete (modelos, runtime ARM64 y dependencias) se descarga del repositorio sin compilar ni instalar paquetes pip.
- Conversion de entrada: Gerber a JSON (recomendado en PC antes de pasar a la placa).
- Interaccion por linea de comandos (`start.sh`, `rk_chat.py`) con seleccion automatica de chip por device tree.
- No se documentan capacidades de tool calling, agentes, vision ni audio.

## Casos de uso

- Personalizacion de serigrafia en PCB: dado el panel superior de la placa y una ilustracion del cliente, el modelo encuadra la imagen automaticamente y exporta un PNG transparente listo para importar en EasyEDA Professional, evitando trabajo manual de mascaras.
- Prototipado rapido de placas con marca: para una placa de desarrollo RK3576/RK3588, generar una imagen de serigrafia con motivo tematico (ejemplo de la model card: montanas, cinta magnetica) sin editar la capa de silkscreen a mano.
- Flujo automatizado en taller de fabricacion: integrar `start.sh` en un pipeline que reciba Gerber, convierta a JSON y produzca `import.png` por placa con tamano fijo, reduciendo iteraciones de diseño.
- Generacion de arte de baja tirada: usar la expansion de prompts en chino para producir variantes de una misma ilustracion orientadas a cada placa, reutilizando el layout RKNN precompilado.
- Investigacion en edge AI generativo: servir como referencia reproducible de despliegue de un modelo de difusion 4B en CPU ARM64 combinado con NPU para tareas de percepcion y NLP, en placas sin GPU.
- Demostraciones de extraccion de layout para EDA: emplear el modelo ONNX de 91 coeficientes en CPU como modelo de regresion de encuadre sin dependencia de NPU, o comparar con el RKNN compilado.
- Educacion y formacion: mostrar un pipeline end-to-end de IA generativa con deteccion de zonas prohibidas y encuadre restringido, con scripts y dependencias offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, FID, CLIP) en la informacion disponible. Los unicos datos de validacion son los de error de regresion: para RK3576 y RK3588, frente a NumPy con cinco inputs, error absoluto maximo < 0,00082 en los 91 coeficientes predichos, y PNG de salida identicos byte a byte. No hay mediciones de velocidad ni de memoria en placa fisica.

## Requisitos de hardware

- Objetivo principal: SoC Rockchip RK3576 o RK3588 con NPU (RKNPU) y driver del fabricante (`librknnrt.so`).
- Sistema: Debian 12 ARM64 o compatible, Python 3.11 del sistema, `libgomp1`, `libstdc++6`.
- Modelos opcionales: Qwen3-4B RKLLM W4A16 G128 (2,93 GB) o W8A8 (4,82 GB) segun chip y cuantizacion.
- Ejecucion de FLUX.2-klein-4B (3.875.544.576 parametros) en CPU ARM64: la model card advierte que es lenta y consume mucha memoria; no se ofrecen cifras de VRAM, RAM ni latencia.
- Despliegue adicional: los artefactos RKNN/RKLLM estan orientados a placas Rockchip; el modelo de layout tambien existe en ONNX para ejecucion en CPU. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Programa ARM64 de inferencia incluido en el repositorio; tambien se puede compilar manualmente segun `docs/arm64.md`.
- El repositorio completo ocupa 13,1 GB y las dos variantes de modelo (RK3576 y RK3588) se pueden descargar por separado excluyendo `rk3588/*` o `rk3576/*`.

## Comparativa con modelos similares

No hay disponibles datos comparativos de rendimiento (FID, CLIP, MMLU u otros) en la informacion proporcionada. Como alternativas funcionales del mismo ecosistema se listan las variantes del autor:

| Variante | Destino de ejecucion | Datos disponibles |
|---|---|---|
| FLUX.2-klein-4B-EDA-Silkscreen-RKNN-RKLLM (este) | RK3576 / RK3588 NPU + CPU ARM64 | 3.875.544.576 parametros, RKNN FP16, RKLLM, ejemplo 44 x 22 mm, 770 descargas |
| FLUX.2-klein-4B-EDA-Silkscreen (universal) | CPU/PC | Datos especificos no disponibles en esta ficha |
| FLUX.2-klein-4B-EDA-Silkscreen-Intel-NPU | Intel NPU | Datos especificos no disponibles en esta ficha |

No se dispone de comparativa frente a modelos de terceros (SAM, ControlNet u otros orientados a encuadre en EDA) en la informacion proporcionada.

## Limitaciones y advertencias

- No verificado en placa fisica: la model card indica explicitamente que los RKNN y RKLLM no se han probado en dispositivo; no se garantiza velocidad ni consumo de memoria。
- El repositorio solo contiene la regresion de layout en RKNN; la inferencia de FLUX se ejecuta en CPU ARM64 y puede ser muy lenta y consumir mucha memoria。
- Compatibilidad verificada contra el simulador de RKNN-Toolkit2 2.3.2, no contra hardware real。
- Licencia no disponible: no consta si se permite uso comercial; debe consultarse antes de produccion。
- Idioma declarado：zh; los prompts y la salida dependen del modelo Qwen3-4B en chino, y no hay soporte multilingue documentado。
- Alineacion precisa con pads concretos: la model card avisa de que depende del mapa base; para alineacion exacta se recomienda usar los temas documentados en `GUIDE.md`。
- Diferentes cuantizaciones de Qwen3-4B se cargan en fases (RKLLM para expansion de prompts y otro formato para codificacion de texto de FLUX), con necesidad de gestionar la memoria disponible en placa。
- Riesgo de alucinacion del modelo de difusion en zonas imprimibles si el modelo de layout predice mal el encuadre; se recomienda inspeccion visual del PNG exportado。
- Ejemplo incluido (44 x 22 mm colocado en capa de silkscreen) no debe usarse tal cual en produccion: hay que sustituir por mapa y dimensiones propios。

## Enlaces

- Repositorio principal: https://huggingface.co/JasonYANG170/FLUX.2-klein-4B-EDA-Silkscreen-RKNN-RKLLM
- Version universal: https://huggingface.co/JasonYANG170/FLUX.2-klein-4B-EDA-Silkscreen
- Version Intel NPU: https://huggingface.co/JasonYANG170/FLUX.2-klein-4B-EDA-Silkscreen-Intel-NPU
- Qwen3.5-4B RKLLM: https://huggingface.co/JasonYANG170/Qwen3.5-4B-RKLLM
- Qwen3.5-9B RKLLM: https://huggingface.co/JasonYANG170/Qwen3.5-9B-RKLLM
- Archivos referenciados en la model card: `examples.md`, `docs/rockchip.md`, `docs/board-format.md`, `docs/arm64.md`, `GUIDE.md`, `release-manifest.json`, `models/rockchip/validation.json`, `docs/device_metrics.json`, `models/rockchip/rk3576/layout.rknn`, `models/rockchip/rk3588/layout.rknn`, `models/layout.onnx`
- Autor: https://huggingface.co/JasonYANG170
