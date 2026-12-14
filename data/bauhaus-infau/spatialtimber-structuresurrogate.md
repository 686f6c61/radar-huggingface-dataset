# Bauhaus-InfAU/SpatialTimber-StructureSurrogate

## Resumen

SpatialTimber-StructureSurrogate es un modelo neuronal de tipo image-to-image desarrollado por Bauhaus-InfAU (Bauhaus-Universität Weimar y TU Dresden) en el marco del proyecto de investigación SpatialTimber, financiado por el programa Zukunft Bau. El modelo actúa como sustituto de simulaciones de elementos finitos: dado un edificio de madera de varias plantas representado sobre una rejilla fija, estima en milisegundos la utilización de cada elemento de muro y forjado, así como el desplazamiento de los forjados.

Se trata de una red U-Net con encoder de estilo ResNet y mecanismos de atención CBAM, con 13.922.282 parámetros y pesos en formato safetensors (55,7 MB). El modelo está pensado para la fase temprana de diseño estructural, donde permite comparar alternativas de forma rápida, pero no para verificar estructuras. Su relevancia radica en que sustituye a simulaciones FEM costosas por inferencia directa sobre una cuadrícula de 32x96 nodos, con una licencia Apache 2.0 permisiva.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | U-Net con encoder de estilo ResNet y atención CBAM (ResNetUNet) |
| Parámetros totales | 13.922.282 (según model card); 13.933.418 según metadatos del Hub |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo image-to-image sobre rejilla fija de 32x96 nodos) |
| Tipos de cuantización | no disponible (pesos en float32) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors, 195 tensores) y checkpoint PyTorch (best_model.pth) |

## Arquitectura y entrenamiento

El modelo es una U-Net (`ResNetUNet`) con encoder de estilo ResNet y bloques de atención CBAM tanto en el bridge como en el decoder. Recibe 20 canales de entrada: 17 capas binarias de geometría (forjados, muros en X y Y por planta, y apoyos) más 3 capas auxiliares generadas por el wrapper `FEMSurrogate.preprocess` (posición a lo largo y ancho de la rejilla, y cercanía al apoyo más próximo). Produce 22 canales de salida: 16 de utilización de elementos y 6 de desplazamiento de forjados. La red multiplica su salida por la entrada, de modo que la utilización es cero donde no hay material y el desplazamiento cero donde no hay forjado.

El entrenamiento se realizó sobre simulaciones de elementos finitos con espesor de muro, material, huecos y cargas fijos en todas las simulaciones. El checkpoint original (`best_model.pth`) corresponde a la época 422 con `val_loss` de 0,004906. No se detalla en la información disponible el número de tokens ni la composición del dataset, ni si hubo RLHF o DPO (no aplica a este tipo de modelo).

## Capacidades

- Predicción de utilización estructural por elemento (muros y forjados) sobre una rejilla de 32x96 nodos.
- Predicción de desplazamiento de forjados de los niveles 1 a 6.
- Sustitución rápida de simulaciones FEM en fase de diseño temprano (inferencia en milisegundos).
- Comparación de alternativas de una misma estructura (la salida de desplazamiento es relativa).
- Procesamiento de geometrías de edificios de hasta 5 plantas más cubierta (19,375 x 59,375 m máximos).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Exploración de alternativas en diseño temprano: el modelo permite evaluar decenas de configuraciones de muros y forjados en milisegundos, sustituyendo simulaciones FEM que tardarían minutos u horas, para descartar opciones antes de un análisis detallado.
- Optimización de la disposición de muros interiores: dado un edificio base, se pueden añadir o mover muros y observar cómo cambia la utilización y el desplazamiento relativo de los forjados, tal como ilustra el ejemplo de la model card (0,335 sin muros interiores frente a 0,081 con cuatro muros).
- Integración en herramientas de diseño paramétrico: el paquete `surrogate` (dos archivos, `model.py` e `inference.py`) se puede incorporar en pipelines de generación de geometrías para obtener una señal rápida de viabilidad estructural.
- Filtrado previo en estudios de sensibilidad: al ser la inferencia muy rápida, permite barrer rangos de parámetros geométricos y seleccionar los candidatos que merecen un análisis FEM completo.
- Docencia e investigación en ingeniería de la madera: sirve como demostrador del proyecto SpatialTimber (Structure Check) para ilustrar el comportamiento de estructuras de CLT de forma interactiva.
- Prototipado de asistentes de diseño estructural: puede actuar como componente de un asistente que compare opciones de forjado y muro en tiempo real, siempre con la advertencia de que no verifica la estructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta el `val_loss` del checkpoint (0,004906 en la época 422) y un ejemplo cualitativo de desplazamiento (0,335 sin muros interiores, 0,081 con cuatro muros interiores en un edificio de 40 x 13,75 m de tres plantas).

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 13,9 millones de parámetros en float32, los pesos ocupan aproximadamente 56 MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; funciona también en CPU (la model card indica que el ejemplo produce la misma predicción en CPU y en GPU).
- Cabe en GPU consumer: sí, en cualquier RTX o equivalente, e incluso en CPU.
- Opciones de despliegue: PyTorch (`torch>=2.0`) con `safetensors`, `numpy>=1.24` y `scipy>=1.10`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles de forma numérica; la model card indica que compara opciones "en milisegundos".

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de sustitución FEM para estructuras de madera en la información proporcionada. No disponible.

## Limitaciones y advertencias

- El modelo no verifica estructuras: es un sustituto para comparar opciones en diseño temprano, no una herramienta de cálculo normativo.
- La unidad del desplazamiento no está resuelta: el código la documenta como milímetros, pero la model card advierte de que resulta demasiado rígida para CLT de 150 mm (factores entre 140 y 1.400 frente a estimaciones de viga). Debe usarse solo de forma relativa.
- Espesor de muro, material, huecos y cargas están fijos en todas las simulaciones de entrenamiento; el modelo no los recibe como entrada y no generaliza a otros valores.
- La rejilla es fija (32x96 nodos, 0,625 m por nodo, máximo 19,375 x 59,375 m) y el edificio debe centrarse en ella.
- La utilización se escala por 85 y el desplazamiento por 10 en `to_real`; valores por encima de 1,0 indican sobrecarga.
- El checkpoint `best_model.pth` es un pickle que solo carga con `weights_only=False`; se recomienda usar `model.safetensors` y verificar el sha256 si se usa el checkpoint.
- Licencia Apache 2.0: permite uso comercial, pero no hay garantías ni soporte asociados.
- No hay información sobre sesgos, alucinación o limitaciones de idioma porque el modelo no es lingüístico.

## Enlaces

- Hugging Face: https://huggingface.co/Bauhaus-InfAU/SpatialTimber-StructureSurrogate
- Repositorio de código (paquete `surrogate`): referenciado en la model card como repositorio del modelo; copia en el repositorio SpatialTimber bajo `stc/src/stc/structure/vendor/surrogate` (URL no disponible en la información proporcionada)
- Proyecto SpatialTimber (Bauhaus-Universität Weimar y TU Dresden, programa Zukunft Bau): URL no disponible en la información proporcionada
