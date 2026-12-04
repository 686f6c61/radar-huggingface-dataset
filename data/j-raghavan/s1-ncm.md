# j-raghavan/s1-ncm

## Resumen

NCM-S1 es un modelo de decisión de "Sistema Uno" construido con Next-Concept Modeling (NCM) por el desarrollador independiente j-raghavan. A diferencia de los modelos generativos de propósito general, NCM-S1 no produce texto libre: lee un contexto de decisión estructurado y rellena de golpe un formulario completo de campos tipados e interdependientes, generándolo de grueso a fino para que los campos resulten mutuamente consistentes y cada uno lleve su propia probabilidad calibrada.

El modelo se compone de dos piezas: un tokenizador multiescala residual VQ-VAE (28,65 M de parámetros) que convierte la respuesta corta en una escalera de códigos `[1,2,4,8]`, y un generador Next-Concept Transformer (26,41 M de parámetros, 8 capas, 8 cabezas, dimensión 512) que produce esa escalera condicionada al contexto. La longitud de contexto es de 264 tokens (prefijo de 256 más la consulta de nivel 0). Se entrenó desde cero íntegramente en una iGPU AMD (Radeon 8060S, Strix Halo) con ROCm, lo que lo convierte en un caso poco habitual de entrenamiento completo en hardware de consumo.

Su relevancia radica en la tesis que defiende: cuando la respuesta es un formulario multifcampo con dependencias internas, generar el formulario de forma jerárquica supera a decidir todos los campos de forma independiente en una sola pasada. Sobre tres familias de formularios (deploy gate, aprobación de facturas, triaje de SLA) obtiene un 94,00 % de coincidencia exacta de formulario completo en test, frente al 91,17 % de la línea base de una pasada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Next-Concept Transformer (generador) + VQ-VAE residual multiescala (tokenizador); atención block-diagonal, RoPE, QK-norm |
| Parametros totales | 55,06 M (tokenizador 28,65 M + generador 26,41 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 264 tokens (prefijo de 256 + consulta de nivel 0) |
| Tipos de cuantizacion | no disponible (exportado a ONNX para ejecución en navegador; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (el modelo opera sobre contextos y opciones con letras, no sobre lenguaje natural libre) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`tokenizer.pt`, `generator.pt`) + exportación ONNX |

## Arquitectura y entrenamiento

El tokenizador es un VQ-VAE residual multiescala de 4 capas, dimensión de embedding 256 y cuatro codebooks de 512 entradas, con escalera residual `[1,2,4,8]` y fine-drop anidado; el vocabulario de entrada GPT-2 se rellena hasta 50304. El generador es un Next-Concept Transformer de 8 capas, 8 cabezas y dimensión 512, con atención block-diagonal, RoPE, QK-norm, prefijo de 256 tokens y cabezas lineales de código no atadas. El contexto entra como tokens GPT-2 en crudo a través del embedding del encoder VQ-VAE; la respuesta es una letra de opción por campo, rellenada a ocho posiciones.

El entrenamiento se realizó en una AMD Ryzen AI Max+ 395 con iGPU Radeon 8060S (gfx1151), 124 GiB de memoria unificada, Ubuntu 24.04, ROCm 7 y BF16, con un coste de aproximadamente 1,35 s por paso con batch de 128. Los datos son 12.000 formularios de entrenamiento, 1.200 de desarrollo y 1.200 de test, generados por reglas exactas autocontenidas (`ncm/forms.py`). El tokenizador se llevó al 100 % de reconstrucción de respuestas en formularios reservados antes de entrenar el generador. El generador se entrenó con entropía cruzada de códigos por nivel sobre el gold duro, con corrupción de condicionamiento de 0,3, hasta 6.000 pasos; la pérdida ponderada cae de ~90 a ~0,001 hacia el paso 5.500, convergiendo alrededor del paso 4.000. La innovación técnica central es la generación de grueso a fino de la escalera de códigos, que fuerza consistencia conjunta entre campos.

## Capacidades

- Relleno de formularios estructurados de campos tipados e interdependientes en una sola llamada, con generación de grueso a fino.
- Salida de una distribución de probabilidad calibrada por campo, restringida a las letras de opción de cada campo.
- Consistencia conjunta entre campos: la coincidencia exacta de formulario completo supera a la de la línea base independiente.
- Clasificación condicional de un solo campo (la jerarquía colapsa y actúa como clasificador condicional).
- Ejecución en navegador mediante exportación ONNX, con cómputo real en el dispositivo.
- No dispone de tool calling, function calling, razonamiento multi-paso libre, visión, audio ni modo thinking.
- No se documentan capacidades multilingües ni de generación de lenguaje natural.

## Casos de uso

- Puerta de despliegue (deploy gate): dado un estado renderizado con sus instrucciones y opciones, el modelo emite de golpe el veredicto de los cuatro campos del formulario, coherente entre sí, para automatizar la aprobación o bloqueo de un despliegue.
- Aprobación de facturas: el modelo rellena el formulario de aprobación (campos como decisión, motivo, nivel de escalado) a partir del contexto de la factura, garantizando que los campos no se contradigan.
- Triaje de SLA: clasificación estructurada de incidencias en un formulario de cuatro campos con reglas exactas, útil para encaminar tickets con consistencia interna.
- Decisión de baja latencia en el borde: con ~55 M de parámetros y exportación ONNX, puede ejecutarse en el navegador o en dispositivos sin GPU dedicada, devolviendo un veredicto completo en una sola pasada.
- Validación de reglas de negocio: al ser las respuestas funciones exactas del estado, sirve como oráculo aprendido para comprobar pipelines de decisión basados en reglas.
- Clasificación condicional de campo único: cuando solo se necesita una etiqueta por contexto, el modelo opera como clasificador condicional compacto.

## Benchmarks y rendimiento

Resultados en formularios reservados, generadores entrenados hasta convergencia:

| Modelo | Escalera | Test formulario completo exacto | Test por campo | Dev formulario completo exacto | Dev por campo |
|---|---|---:|---:|---:|---:|
| NCM-S1 (grueso a fino) | [1,2,4,8] | 0,9400 | 0,9762 | 0,9333 | 0,9710 |
| Línea base de una pasada (independiente) | [8] | 0,9117 | 0,9679 | 0,9208 | 0,9690 |

NCM-S1 supera a la línea base en 2,8 puntos en test y 1,3 en dev en formulario completo; la brecha de formulario completo es mayor que la de por campo, lo que respalda el efecto de consistencia conjunta del diseño.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida; con ~55 M de parámetros en BF16 los pesos ocupan del orden de 110 MB, y el repo completo pesa 1,0 GB.
- GPU recomendadas: cualquier GPU moderna; el entrenamiento se hizo en una iGPU AMD Radeon 8060S (Strix Halo) con ROCm 7.
- Cabe holgadamente en GPU de consumo e incluso en CPU; la demo oficial se ejecuta en el navegador vía ONNX.
- Opciones de despliegue: exportación ONNX (demo web), PyTorch con el repositorio de entrenamiento (`ncm.ncm_build`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~1,35 s por paso de entrenamiento con batch 128 en la iGPU; no se publican cifras de latencia de inferencia.

## Comparativa con modelos similares

No se dispone de modelos comparables directamente en la información proporcionada; la única referencia es la línea base del propio autor:

| Modelo | Parámetros | Contexto | Test formulario completo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NCM-S1 | 55,06 M | 264 | 0,9400 | Apache 2.0 | Hugging Face + ONNX |
| Línea base una pasada [8] | mismo backbone y trainer | 264 | 0,9117 | Apache 2.0 | configuración del repo |

## Limitaciones y advertencias

- Dominio restringido: entrenado y evaluado solo en tres familias de formularios de cuatro campos con gold calculado por reglas; no generaliza a texto libre ni a formularios arbitrarios sin reentrenamiento.
- Sin capacidades generativas de lenguaje, tool calling ni razonamiento multi-paso; no es un sustituto de un LLM de propósito general.
- La ventaja del diseño desaparece en preguntas de un solo campo, donde equivale a un clasificador condicional.
- Riesgo de alucinación estructural: puede producir formularios sintácticamente válidos pero incorrectos si el contexto cae fuera de la distribución de entrenamiento.
- Contexto muy corto (264 tokens), lo que limita contextos de decisión largos.
- No se documentan sesgos, idiomas soportados ni evaluaciones de robustez fuera de las tres familias de formularios.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni se documenta un proceso de producción.
- Modelo con 0 descargas y 0 likes en el momento de la ficha; madurez y soporte comunitario mínimos.

## Enlaces

- Hugging Face: https://huggingface.co/j-raghavan/s1-ncm
- Demo en navegador: https://j-raghavan.github.io/s1-ncm/
- Repositorio de código y entrenamiento: https://github.com/j-raghavan/s1-ncm
- Dataset: https://huggingface.co/datasets/j-raghavan/s1-decision-data
- Paper (arXiv): https://arxiv.org/abs/2610.14162
- Configuración NCM-S1: `ncm/configs/decisions.yaml` (en el repositorio)
- Configuración línea base: `ncm/configs/decisions-baseline.yaml` (en el repositorio)
- Registro de cómputo: `COMPUTE_LOG.md` (en el repositorio)
